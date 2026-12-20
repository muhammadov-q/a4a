"""Run a model on the exercises, with the MCP tools or without tools, and score its answers.

    uv run a4a run-model out/packaging/exercises.jsonl --mode tools \\
        --base-url http://127.0.0.1:8000/v1 --model qwen3-8b \\
        -- uv run python toolsets/pypa_packaging/server.py
    uv run a4a run-model out/packaging/exercises.jsonl --mode none --base-url ... --model ...

The endpoint is any OpenAI-compatible server with tool calling (e.g. vLLM). The API key is read
from $OPENAI_API_KEY. Writes one JSON line per exercise to out/runs/<model>-<mode>.jsonl and
prints success rates per kind and horizon.

Per exercise it records: passed, the parsed answer, tool calls and tool errors, which tools were
used, and whether they include every tool of the reference solution (a tool-retrieval signal).
The full trace of each run (every request, see `traces/format.py`) goes to out/traces/<same name>.jsonl.gz.

--examples puts worked examples (recorded runs from a trace file) before the task. --exercises from
`a4a toolgym-exercises` work like any others.

--tool-choice forces tool use, because a model that may choose often makes no call at all:
    auto    the model decides (default)
    first   the first request must call a tool; after that the model decides
    always  every request must call a tool. A submit_answer tool is added to end the run, so the
            tool list is one tool longer, and the answer comes from that tool's argument.

Two options keep the harness from deciding a result:
    --repair-calls  a message that is nothing but {"name": <an offered tool>, "arguments": {...}} is a tool call
                    that the model wrote as text (small models do this after a few calls). It is run as a call
                    instead of being taken as the final answer.
    --plain-text    a tool result that is text is shown as it is, not as a JSON string in quotes. For tools
                    whose result is terminal output.

--no-repeat stops a loop: a call with the same tool and arguments as an earlier call of the run is not run again
(the tools here keep no state, so it would give the same result). The model is told so, and the call counts as a
tool error. Small models at temperature 0 otherwise send one failing call until the step limit.

--start FILE begins runs in the middle: each line is {"id": <exercise id>, "messages": [...]}, the conversation so
far (for example another model's run up to a failed call). Only these exercises are run, and the model goes on
from the last message. The first message must be the instruction this run would give, so that a continuation
is made under the same instruction as a fresh run. `a4a train-recovery` uses it.

If the tool server ends during a run (the Python tool does so when its sandbox is gone), the run stops with an
error and nothing is saved: answers given without a working tool must not be scored.
The same holds when the model server cannot be reached: a question without a reply is not a wrong answer. A request
the server refuses, such as a conversation that is too long, is saved as a failed question.

--no-template-options leaves the thinking switch out of every request. Every request otherwise carries it
(`chat_template_kwargs`), which a Qwen3 server needs and most servers ignore; vLLM with Mistral's tokenizer
refuses such a request, and a refused request counts as a failed question.

--reference FILE adds text under a question: each line is {"id": <exercise id>, "reference": <text>}; an exercise
without a line, or with no text, is asked as it is. `a4a corpus-benchmark` uses it to give an API reference. The
file name does not change, so give such runs their own --tag.
"""

import argparse
import asyncio
import json
import re
import sys
import time
from collections import defaultdict
from contextlib import AsyncExitStack
from pathlib import Path
from types import SimpleNamespace

import anyio
from mcp import ClientSession, McpError, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CONNECTION_CLOSED
from openai import APIConnectionError, AsyncOpenAI

from a4a.evaluation.exercise_check import check
from a4a.evaluation.reference_calls import output_value
from a4a.paths import REPO_ROOT
from a4a.traces.format import add_request, new_trace, read_traces, write_traces

TOPIC = "Python package versions and dependencies"  # what the packaging exercises are about; --topic replaces it
SYSTEM = {
    "tools": "You solve tasks about Python package versions and dependencies. Use the tools whenever they help; "
             "do not guess what a tool would return. When you are done, reply with only the final answer as a "
             "JSON value (true or false, a number, a string, a list or an object) and nothing else.",
    "none": "You solve tasks about Python package versions and dependencies. Reply with only the final answer as "
            "a JSON value (true or false, a number, a string, a list or an object) and nothing else.",
}
SUBMIT_TOOL = {"type": "function", "function": {
    "name": "submit_answer",
    "description": "Give your final answer and end the task. Call this once you know the answer.",
    "parameters": {"type": "object", "properties": {"answer": {"description": "The final answer as a JSON value"}},
                   "required": ["answer"]}}}
REPEATED = "Error: you already made this exact call, and it would give the same result again. Change the call, or give your final answer."
REMINDER = "Reply with only the final answer as a JSON value (true or false, a number, a string, a list or an object) and nothing else."
REFERENCE_INTRO = "\n\nParts of the library that may help (the signature, then the start of the documentation):\n"
MAX_OUTPUT = 20_000  # characters of one tool output that the model is shown
SUBMIT_HINT = " When you are done, give the final answer by calling submit_answer, not as text."


def load_examples(path: Path, n: int, min_calls: int = 0) -> list[dict]:
    """Worked examples for the prompt, as chat messages: n runs from a trace file (see `traces/format.py`).

    Each example is a task, the tool calls with their outputs, and the final answer. The runs with the
    most different tools come first, and runs with a failed call are left out. For ToolGym chains the
    final answer is the last call's output, because their own answer is a sentence and our tasks want
    a JSON value. The examples must use tools that the model is also offered.
    """
    def different_tools(trace: dict) -> int:
        last = trace["requests"][-1]["messages"]
        return len({c["function"]["name"] for m in last for c in m.get("tool_calls") or []})

    def clean(trace: dict) -> bool:
        last = trace["requests"][-1]["messages"]
        return not any(m["role"] == "tool" and str(m.get("content", "")).startswith(("Error", "\"Error")) for m in last)

    traces = [t for t in read_traces(path) if (t["outcome"] or {}).get("tool_calls", 0) >= min_calls and clean(t)]
    traces.sort(key=lambda t: (-different_tools(t), t["task_id"]))
    load_examples.task_ids = [t["task_id"] for t in traces[:n]]  # so the caller can leave these tasks out of the run
    messages = []
    for number, trace in enumerate(traces[:n]):
        last = trace["requests"][-1]
        turns = json.loads(json.dumps(last["messages"][1:]))  # without the system prompt
        outputs = [m["content"] for m in turns if m["role"] == "tool"]
        answer = outputs[-1] if trace["source"] == "toolgym" and outputs else last["response"].get("content") or ""
        for m in turns:  # call ids must be unique in the whole conversation
            for call in m.get("tool_calls") or []:
                call["id"] = f"example{number}_{call['id']}"
            if m["role"] == "tool":
                m["tool_call_id"] = f"example{number}_{m['tool_call_id']}"
        messages += [*turns, {"role": "assistant", "content": answer}]
    return messages


async def list_tools(session: ClientSession) -> list[dict]:
    """The server's tools in OpenAI function format."""
    return [{"type": "function", "function": {"name": t.name, "description": t.description, "parameters": t.inputSchema}}
            for t in (await session.list_tools()).tools]


def same_call(name: str, arguments: str | None) -> tuple[str, str]:
    """A call as a key: the tool and its arguments, read as JSON when they are, so spacing does not make a call new."""
    try:
        return name, json.dumps(json.loads(arguments or "{}"), sort_keys=True)
    except json.JSONDecodeError:
        return name, arguments or ""


def is_json(text: str) -> bool:
    """Whether a reply is a JSON value and nothing else (a ``` fence around it is fine)."""
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", (text or "").strip())
    try:
        json.loads(text)
    except json.JSONDecodeError:
        return text.lower() in ("true", "false")
    return True


def call_in_text(text: str, offered: list) -> dict | None:
    """The tool call a message consists of, if the model wrote one as text: {"name": an offered tool, "arguments": {...}}."""
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", (text or "").strip())
    text = re.sub(r"^<tool_call>\s*|\s*</tool_call>$", "", text)
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return None
    names = {tool["function"]["name"] for tool in offered}
    if isinstance(value, dict) and set(value) == {"name", "arguments"} and value["name"] in names and isinstance(value["arguments"], dict):
        return value
    return None


def parse_answer(text: str):
    """The model's final answer as a JSON value, or None if it is not one."""
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", (text or "").strip())
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        pass
    else:
        # models sometimes wrap a plain answer, e.g. {"result": -1}; no exercise expects such an object
        if isinstance(value, dict) and len(value) == 1 and next(iter(value)) in ("result", "answer", "value"):
            return next(iter(value.values()))
        return value
    if text.lower() in ("true", "false"):
        return text.lower() == "true"
    # last resort: a bare string answer, e.g. 1.0rc1 without quotes
    return text if text and "\n" not in text and len(text) < 200 else None


class ToolServerLost(RuntimeError):
    """The tool server is gone. Its error must not reach the model as a tool error: the run would be scored without a working tool."""


class ModelServerLost(RuntimeError):
    """The model server cannot be reached. Saved as a failed question, this would be scored as a wrong answer of the model."""


def server_lost(error: Exception) -> bool:
    return isinstance(error, (anyio.ClosedResourceError, anyio.BrokenResourceError)) or (isinstance(error, McpError) and error.error.code == CONNECTION_CLOSED)


async def solve(ex: dict, args, client: AsyncOpenAI, session: ClientSession | None, tools: list) -> dict:
    forced = args.mode == "tools" and args.tool_choice != "auto"
    always = args.mode == "tools" and args.tool_choice == "always"
    offered = [*tools, SUBMIT_TOOL] if always else tools
    system = getattr(args, "system", None) or SYSTEM[args.mode]
    if getattr(args, "topic", None):  # exercises about another library than packaging
        system = system.replace(TOPIC, args.topic)
    system += SUBMIT_HINT if always else ""  # `a4a usability` brings its own
    reference = getattr(args, "references", {}).get(ex["id"])
    question = ex["task"] + (REFERENCE_INTRO + reference if reference else "")
    messages = [{"role": "system", "content": system}, *getattr(args, "example_messages", []), {"role": "user", "content": question}]
    start = getattr(args, "start_messages", {}).get(ex["id"])
    if start:
        if start[0] != messages[0]:
            raise ValueError("the start messages begin with another instruction than this run would give")
        messages = json.loads(json.dumps(start))
    full_trace = new_trace("model", ex["id"], ex["task"], offered, kind=ex["kind"], horizon=ex["horizon"], model=args.model,
                           tool_set=args.tag or ("none" if args.mode == "none" else "function"),
                           meta={"thinking": args.thinking, "tool_choice": args.tool_choice,
                                 "example_messages": len(getattr(args, "example_messages", [])), "no_repeat": getattr(args, "no_repeat", False),
                                 **({"start_messages": len(start)} if start else {}), **({"reference": True} if reference else {})})
    used, calls, errors, tokens, finish, raw, trace, answer = [], 0, 0, 0, "max_steps", None, [], None
    reminded, repaired, limit = False, 0, getattr(args, "max_output", None) or MAX_OUTPUT
    plain_text, no_repeat, sent, repeated = getattr(args, "plain_text", False), getattr(args, "no_repeat", False), set(), 0
    for step in range(args.max_steps):
        tool_choice = None if not offered else "required" if always or (forced and step == 0) else "auto"
        started = time.monotonic()
        request = dict(model=args.model, messages=messages, temperature=0, max_tokens=4096 if args.thinking else 1024)
        if not getattr(args, "no_template_options", False):
            request["extra_body"] = {"chat_template_kwargs": {"enable_thinking": args.thinking}}
        if offered:
            request |= dict(tools=offered, tool_choice=tool_choice)
        response = await client.chat.completions.create(**request)
        tokens += response.usage.total_tokens if response.usage else 0
        msg = response.choices[0].message
        add_request(full_trace, messages, offered, tool_choice, msg.model_dump(exclude_none=True), response.choices[0].finish_reason,
                    response.usage.model_dump(exclude_none=True) if response.usage else None, time.monotonic() - started)
        tool_calls, said = msg.tool_calls, msg.model_dump(exclude_none=True)
        if not tool_calls:
            # without a reasoning parser on the server, a thinking model's reasoning stays in the content
            final = re.sub(r"<think>.*?</think>", "", msg.content or "", flags=re.S).strip()
            written = call_in_text(final, offered) if getattr(args, "repair_calls", False) else None
            if written:  # a tool call that came as text: run it like any other call
                repaired += 1
                call = {"id": f"repaired{step}", "type": "function", "function": {"name": written["name"], "arguments": json.dumps(written["arguments"])}}
                tool_calls = [SimpleNamespace(id=call["id"], function=SimpleNamespace(**call["function"]))]
                said = {"role": "assistant", "content": "", "tool_calls": [call]}
        if not tool_calls:
            raw = final[:500]
            answer = parse_answer(final)
            if getattr(args, "remind", False) and not reminded and not is_json(final):
                # a sentence where a value was asked for: say once more what the answer must look like, in every mode alike
                reminded = True
                messages += [msg.model_dump(exclude_none=True), {"role": "user", "content": REMINDER}]
                continue
            finish = "answered"
            break
        messages.append(said)
        submitted = False
        for tc in tool_calls:
            if always and tc.function.name == "submit_answer":
                try:
                    answer, submitted = json.loads(tc.function.arguments or "{}").get("answer"), True
                except json.JSONDecodeError:
                    errors += 1
                    messages.append({"role": "tool", "tool_call_id": tc.id, "content": "Error: the arguments are not valid JSON"})
                    continue
                raw = json.dumps(answer)[:500]
                break
            calls += 1
            used.append(tc.function.name)
            key = same_call(tc.function.name, tc.function.arguments)
            if no_repeat and key in sent:
                content, errors, repeated = REPEATED, errors + 1, repeated + 1
            else:
                sent.add(key)
                try:
                    result = await session.call_tool(tc.function.name, json.loads(tc.function.arguments or "{}"))
                    value = None if result.isError else output_value(result)
                    content = result.content[0].text if result.isError else value if plain_text and isinstance(value, str) else json.dumps(value)
                    errors += result.isError
                except Exception as e:  # noqa: BLE001  (bad JSON arguments or an unknown tool count as a tool error)
                    if server_lost(e):
                        raise ToolServerLost(f"the tool server ended during the run ({e}); nothing is saved") from e
                    content, errors = f"Error: {e}", errors + 1
            if len(content) > limit:  # one huge output must not fill the model's context
                content = content[:limit] + f"\n[output cut: {len(content):,} characters in all]"
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": content})
            trace.append({"tool": tc.function.name, "arguments": tc.function.arguments, "output": content[:500]})
        if submitted:
            finish = "answered"
            break
    reference_tools = {c["tool"] for c in ex["reference_calls"]}
    passed = finish == "answered" and check(ex, answer)
    full_trace["outcome"] = {"passed": passed, "answer": answer, "finish": finish, "tool_calls": calls, "tool_errors": errors}
    return {"id": ex["id"], "kind": ex["kind"], "horizon": ex["horizon"], "mode": args.mode, "model": args.model,
            "passed": passed, "answer": answer, "raw": raw, "finish": finish,
            "tool_calls": calls, "tool_errors": errors, "tools_used": sorted(set(used)),
            "used_all_reference_tools": reference_tools <= set(used), "reference_call_count": ex["reference_call_count"], "reminded": reminded, "repaired_calls": repaired,
            **({"repeated_calls": repeated} if no_repeat else {}), "tokens": tokens, "trace": trace, "full_trace": full_trace}


async def run(exercises: list[dict], args) -> list[dict]:
    client = AsyncOpenAI(base_url=args.base_url)
    async with AsyncExitStack() as stack:
        session, tools = None, []
        if args.mode == "tools":
            read, write = await stack.enter_async_context(
                stdio_client(StdioServerParameters(command=args.command[0], args=args.command[1:])))
            session = await stack.enter_async_context(ClientSession(read, write))
            await session.initialize()
            tools = await list_tools(session)
        limit = asyncio.Semaphore(args.concurrency)

        async def one(ex):
            async with limit:
                try:
                    return await solve(ex, args, client, session, tools)
                except ToolServerLost:
                    raise
                except APIConnectionError as e:
                    raise ModelServerLost(f"the model server could not be reached ({e}); nothing is saved") from e
                except Exception as e:  # noqa: BLE001  (record a request the server refused, such as one that is too long, instead of stopping the run)
                    return {"id": ex["id"], "kind": ex["kind"], "horizon": ex["horizon"], "mode": args.mode,
                            "model": args.model, "passed": False, "finish": f"error: {e!r}"[:300]}

        return await asyncio.gather(*(one(ex) for ex in exercises))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("exercises", type=Path)
    parser.add_argument("command", nargs="*", help="command that starts the MCP server on stdio (after --), for --mode tools")
    parser.add_argument("--mode", choices=("tools", "none"), required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--concurrency", type=int, default=16)
    parser.add_argument("--max-steps", type=int, default=40)
    parser.add_argument("--limit", type=int, help="only the first N exercises (for a smoke test)")
    parser.add_argument("--horizon", choices=("short", "long"), help="only exercises of this horizon")
    parser.add_argument("--thinking", action="store_true", help="let Qwen3-style models think before answering")
    parser.add_argument("--no-template-options", action="store_true",
                        help="send no chat-template options (the thinking switch): a server with Mistral's tokenizer refuses a request that has them")
    parser.add_argument("--topic", help=f"what the exercises are about, for the instruction to the model; default: {TOPIC!r}")
    parser.add_argument("--remind", action="store_true", help="if the final message is not a JSON value, ask once more for only the value")
    parser.add_argument("--repair-calls", action="store_true", help="run a tool call that the model wrote as text, instead of taking it as the answer")
    parser.add_argument("--plain-text", action="store_true", help="show a tool result that is text as it is, not as a JSON string")
    parser.add_argument("--no-repeat", action="store_true", help="do not run a call that is the same as an earlier one; tell the model instead")
    parser.add_argument("--max-output", type=int, default=MAX_OUTPUT, help="characters of one tool output shown to the model; the rest is cut")
    parser.add_argument("--tag", help="label for the output file name, e.g. the tool set's granularity")
    parser.add_argument("--tool-choice", choices=("auto", "first", "always"), default="auto",
                        help="force tool use: see the top of this file")
    parser.add_argument("--start", type=Path, help="JSONL of {id, messages}: run only these exercises, each from its messages on (see the top of this file)")
    parser.add_argument("--reference", type=Path, help="JSONL of {id, reference}: text added under each question (see the top of this file)")
    parser.add_argument("--examples", type=Path, help="trace file with worked examples to put before the task (see load_examples)")
    parser.add_argument("--n-examples", type=int, default=3)
    parser.add_argument("--examples-min-calls", type=int, default=0, help="only use example runs with at least this many tool calls")
    args = parser.parse_args()
    args.example_messages = load_examples(args.examples, args.n_examples, args.examples_min_calls) if args.examples else []
    if args.examples and args.mode != "tools":
        parser.error("--examples needs --mode tools: the examples call tools")
    if args.mode == "tools" and not args.command:
        parser.error("--mode tools needs the MCP server command after --")
    if args.start and args.examples:
        parser.error("--start and --examples do not go together: the start messages hold the whole conversation")
    args.start_messages = {row["id"]: row["messages"] for row in map(json.loads, args.start.read_text().splitlines())} if args.start else {}
    args.references = {row["id"]: row["reference"] for row in map(json.loads, args.reference.read_text().splitlines())} if args.reference else {}

    shown_tasks = set(getattr(load_examples, "task_ids", [])) if args.examples else set()  # never test a task that is shown as an example
    exercises = [ex for ex in map(json.loads, open(args.exercises)) if args.horizon in (None, ex["horizon"]) and ex["id"] not in shown_tasks
                 and (not args.start or ex["id"] in args.start_messages)][: args.limit]
    try:
        results = asyncio.run(run(exercises, args))
    except* (ToolServerLost, ModelServerLost) as lost:  # the client's task group wraps it
        sys.exit(str(lost.exceptions[0]))
    forced = f"force-{args.tool_choice}" if args.tool_choice != "auto" else None
    shown = f"examples{args.n_examples}" if args.examples else None
    suffix = "".join(f"-{part}" for part in (args.tag, args.horizon, "thinking" if args.thinking else None, forced, shown, "norepeat" if args.no_repeat else None) if part)
    out = REPO_ROOT / "out" / "runs" / f"{args.model}-{args.mode}{suffix}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    write_traces(REPO_ROOT / "out" / "traces" / f"{out.name}.gz", [r.pop("full_trace") for r in results if "full_trace" in r])
    out.write_text("".join(json.dumps(r) + "\n" for r in results))

    groups = defaultdict(list)
    for r in results:
        groups[(r["horizon"], r["kind"])].append(r)
    print(f"{args.model}, mode={args.mode}")
    print(f"{'horizon':8} {'kind':24} {'passed':>8}")
    for (horizon, kind), rs in sorted(groups.items()):
        print(f"{horizon:8} {kind:24} {sum(r['passed'] for r in rs):3}/{len(rs):<4}")
    passed = sum(r["passed"] for r in results)
    print(f"total {passed}/{len(results)} ({passed / len(results):.0%}) -> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
