"""vLLM tool-call parsers for Phi-4-mini, one for each of the two formats it is served in.

    vllm serve microsoft/Phi-4-mini-instruct --enable-auto-tool-choice --chat-template phi4_mini_tools.jinja \\
        --tool-parser-plugin phi4_mini_parser.py --tool-call-parser phi4_mini_native

phi4_mini_native reads the format of the model card, <|tool_call|>[{"name": ..., "arguments": {...}}]<|/tool_call|>,
which phi4_mini_tools.jinja asks for. phi4_mini_functools reads functools[{"name": ..., "arguments": {...}}], which
vLLM's own template for the model asks for (phi4_mini_functools.jinja). vLLM's own parser for that format
(phi4_mini_json) ends a call at the first "]", which Python code or SQL in an argument often contains. Both
parsers here read the JSON after the mark to its real end, with or without a closing mark, as a list or as one
call. Output they cannot read stays the text of the message. Streaming is not supported. Written for vLLM 0.32;
serve_student.sbatch loads the file (PLUGIN).
"""

import json
from collections.abc import Sequence

from vllm.entrypoints.generate.base.protocol import DeltaMessage, ExtractedToolCallInformation, FunctionCall, ToolCall
from vllm.entrypoints.openai.chat_completion.protocol import ChatCompletionRequest
from vllm.renderers.chat_utils import make_tool_call_id
from vllm.tool_parsers.abstract_tool_parser import ToolParser, ToolParserManager


def calls_in(text: str, start: str) -> tuple[str, list[dict]] | None:
    """The text before the first call mark and the calls after it, or None if there is no call that can be read."""
    before, mark, rest = text.partition(start)
    if not mark:
        return None
    try:
        value, _ = json.JSONDecoder().raw_decode(rest.lstrip())
    except json.JSONDecodeError:
        return None
    found = []
    for call in value if isinstance(value, list) else [value]:
        if not isinstance(call, dict) or not isinstance(call.get("name"), str):
            return None
        arguments = call.get("arguments", call.get("parameters", {}))
        if not isinstance(arguments, dict):
            return None
        found.append({"name": call["name"], "arguments": arguments})
    return (before.strip(), found) if found else None


class Phi4MiniNativeToolParser(ToolParser):
    start = "<|tool_call|>"

    def extract_tool_calls(self, model_output: str, request: ChatCompletionRequest) -> ExtractedToolCallInformation:
        read = calls_in(model_output, self.start)
        if read is None:
            return ExtractedToolCallInformation(tools_called=False, tool_calls=[], content=model_output)
        before, calls = read
        return ExtractedToolCallInformation(tools_called=True, content=before or None, tool_calls=[
            ToolCall(id=make_tool_call_id(), type="function",
                     function=FunctionCall(name=call["name"], arguments=json.dumps(call["arguments"], ensure_ascii=False)))
            for call in calls])

    def extract_tool_calls_streaming(self, previous_text: str, current_text: str, delta_text: str,
                                     previous_token_ids: Sequence[int], current_token_ids: Sequence[int],
                                     delta_token_ids: Sequence[int], request: ChatCompletionRequest) -> DeltaMessage | None:
        raise NotImplementedError("the Phi-4-mini parsers read whole answers only; send the request without stream")


class Phi4MiniFunctoolsToolParser(Phi4MiniNativeToolParser):
    start = "functools"


# registered now, not by name for a later import: a plugin file is not a module that can be imported again
ToolParserManager.register_module(name="phi4_mini_native", module=Phi4MiniNativeToolParser)
ToolParserManager.register_module(name="phi4_mini_functools", module=Phi4MiniFunctoolsToolParser)
