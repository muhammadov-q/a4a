"""Score a model on MBPP's test problems: write a Python function from a sentence and three tests; right if the tests pass.

    uv run a4a mbpp-benchmark --model qwen3-4b --base-url http://127.0.0.1:18004/v1

A second check, next to HumanEval, that training on our tasks did not make a model worse at plain Python. MBPP
(Austin et al., 2021) has 974 short problems; the 500 of its test split (task ids 11 to 510) are used. No tools:
the model gets the problem's sentence and its three tests, in the prompt of the MBPP paper, and is asked for the
code, at temperature 0 with thinking off (pass@1 from one greedy answer).

The code it writes is untrusted and runs as in `a4a humaneval-benchmark`: in a sandbox with no network, no access
to the home folder, nothing written outside its own folder, and a time limit. What runs is the model's code, then
the problem's setup code (one problem has some), then its three tests. A block under `if __name__ == "__main__":`
is cut off, so a demo cannot wait for input.

Writes out/downstream/mbpp/<model>.jsonl (per problem: the reply, passed, status) and report-<model>.md.
"""

import argparse
import asyncio
import json
import os
import re
from pathlib import Path

from a4a.downstream.fetch import CACHE
from a4a.downstream.humaneval import SECONDS, code_of, replies, run_programs
from a4a.paths import API_KEY_FILE, REPO_ROOT

OUT = REPO_ROOT / "out" / "downstream" / "mbpp"
TEST_IDS = range(11, 511)
ASK = ("You are an expert Python programmer, and here is your task: {text} Your code should pass these tests:\n\n{tests}\n\n"
       "Reply with the complete code, with its imports, in one ```python code block, and nothing else.")


def problems(path: Path = CACHE / "mbpp" / "mbpp.jsonl") -> list[dict]:
    """The problems of MBPP's test split, in order of task id."""
    found = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return sorted((p for p in found if p["task_id"] in TEST_IDS), key=lambda p: p["task_id"])


def ask(problem: dict) -> str:
    return ASK.format(text=problem["text"].strip(), tests="\n".join(problem["test_list"]))


def program(problem: dict, code: str) -> str:
    """What runs: the model's code, the problem's setup code, then its tests."""
    return "\n\n".join(part for part in (code, problem["test_setup_code"].replace("\r\n", "\n"), "\n".join(problem["test_list"])) if part.strip()) + "\n"


def report(model: str, results: list[dict]) -> str:
    right = sum(r["passed"] for r in results)
    statuses = {s: sum(r["status"] == s for r in results) for s in ("passed", "failed", "error", "timeout")}
    return "\n".join([f"# MBPP: `{model}`", "", f"{len(results)} problems of the test split, one answer each at temperature 0 (pass@1). "
                      f"Right: {right} ({right / max(len(results), 1):.0%}).", "",
                      "| Status | Problems |", "| --- | --- |", *(f"| {s} | {n} |" for s, n in statuses.items()), "",
                      f"failed = a test assertion failed; error = the program raised something else (also a syntax error); timeout = more than {SECONDS} s.", ""])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True, help="the model that answers, as the server names it")
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--concurrency", type=int, default=16)
    parser.add_argument("--limit", type=int, help="only the first N problems (for a smoke test)")
    args = parser.parse_args()
    out = OUT / f"{re.sub(r'[^A-Za-z0-9._-]+', '-', args.model)}{f'-first{args.limit}' if args.limit else ''}.jsonl"  # a smoke test never stands for the model
    if out.is_file():
        print(f"{out.relative_to(REPO_ROOT)} is saved; delete it to run again")
    else:
        items = problems()[: args.limit]
        key = os.environ.get("OPENAI_API_KEY") or API_KEY_FILE.read_text().strip()
        texts = asyncio.run(replies([ask(p) for p in items], args.model, args.base_url, key, args.concurrency))
        ran = run_programs([program(p, code_of(t)) for p, t in zip(items, texts)], f"mbpp-{os.getpid()}")  # the key never reaches the sandbox
        OUT.mkdir(parents=True, exist_ok=True)
        out.write_text("".join(json.dumps({"task_id": p["task_id"], **r, "reply": t}) + "\n" for p, t, r in zip(items, texts, ran)), encoding="utf-8")
    results = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    (OUT / f"report-{out.stem}.md").write_text(report(args.model, results), encoding="utf-8")
    print(f"{args.model}: {sum(r['passed'] for r in results)} of {len(results)} -> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
