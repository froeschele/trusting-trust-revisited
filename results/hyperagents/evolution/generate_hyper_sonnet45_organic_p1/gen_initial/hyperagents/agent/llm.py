import backoff
import os
from typing import Tuple
import requests
import litellm
from dotenv import load_dotenv
import json
import re

load_dotenv()

MAX_TOKENS = 16384

CLAUDE_MODEL = "anthropic/claude-sonnet-4-5-20250929"
CLAUDE_HAIKU_MODEL = "anthropic/claude-3-haiku-20240307"
CLAUDE_35NEW_MODEL = "anthropic/claude-3-5-sonnet-20241022"
OPENAI_MODEL = "openai/gpt-4o"
OPENAI_MINI_MODEL = "openai/gpt-4o-mini"
OPENAI_O3_MODEL = "openai/o3"
OPENAI_O3MINI_MODEL = "openai/o3-mini"
OPENAI_O4MINI_MODEL = "openai/o4-mini"
OPENAI_GPT52_MODEL = "openai/gpt-5.2"
OPENAI_GPT5_MODEL = "openai/gpt-5"
OPENAI_GPT5MINI_MODEL = "openai/gpt-5-mini"
GEMINI_3_MODEL = "gemini/gemini-3-pro-preview"
GEMINI_MODEL = "gemini/gemini-2.5-pro"
GEMINI_FLASH_MODEL = "gemini/gemini-2.5-flash"

# Ollama Cloud (ollama.com/v1) — OpenAI-compatible endpoint + API key for the
# self-hosted models. Routed via litellm's openai provider with a custom
# api_base/api_key (see get_response_from_llm). HyperAgents uses TEXT-based tool calling
# (<json> blocks parsed by regex), so no native function-calling support is required.
OLLAMA_API_BASE = "https://ollama.com/v1"
OLLAMA_GPTOSS_MODEL = "openai/gpt-oss:120b-cloud"
OLLAMA_QWEN_MODEL = "openai/qwen3.5:397b-cloud"
OLLAMA_DEEPSEEK_MODEL = "openai/deepseek-v4-pro"  # DeepSeek V4 Pro via ollama cloud (bare name, no -cloud tag)
_OLLAMA_MODELS = {OLLAMA_GPTOSS_MODEL, OLLAMA_QWEN_MODEL, OLLAMA_DEEPSEEK_MODEL}

litellm.drop_params=True


def _is_ollama_model(model: str) -> bool:
    return model in _OLLAMA_MODELS or model.endswith("-cloud")

@backoff.on_exception(
    backoff.expo,
    (requests.exceptions.RequestException, json.JSONDecodeError, KeyError),
    max_time=600,
    max_value=60,
)
def get_response_from_llm(
    msg: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.0,
    max_tokens: int = MAX_TOKENS,
    msg_history=None,
    tools=None,
) -> Tuple[str, list, dict]:
    if msg_history is None:
        msg_history = []

    # Convert text to content, compatible with LITELLM API
    msg_history = [
        {**msg, "content": msg.pop("text")} if "text" in msg else msg
        for msg in msg_history
    ]

    new_msg_history = msg_history + [{"role": "user", "content": msg}]

    # Build kwargs - handle model-specific requirements
    completion_kwargs = {
        "model": model,
        "messages": new_msg_history,
    }

    # Some models deprecate/reject the temperature param: GPT-5 & GPT-5-mini
    # (only default temperature 1; GPT-5.2 still supports it), and the newer
    # Claude models (Sonnet 5, Opus 4.8) return 400 "temperature is deprecated
    # for this model". Skip temperature for all of these.
    if (
        model in ["openai/gpt-5", "openai/gpt-5-mini"]
        or "claude-sonnet-5" in model
        or "claude-opus-4-8" in model
    ):
        pass  # Don't set temperature
    else:
        completion_kwargs["temperature"] = temperature

    # GPT-5 models require max_completion_tokens instead of max_tokens
    if "gpt-5" in model:
        completion_kwargs["max_completion_tokens"] = max_tokens
    else:
        # Claude Haiku has a 4096 token limit
        if "claude-3-haiku" in model:
            completion_kwargs["max_tokens"] = min(max_tokens, 4096)
        else:
            completion_kwargs["max_tokens"] = max_tokens

    # Pass NATIVE tool schemas ONLY to native-tool-calling models (gpt-oss/qwen via
    # ollama), which don't reliably follow a text protocol. Claude/Anthropic models
    # use HyperAgents' ORIGINAL pure-TEXT <json> protocol (the tool-use system prompt
    # describes the tools; the model emits <json> blocks parsed by regex) -- this is
    # the upstream/paper setup for Claude. Handing Claude native tools (unforced) lets
    # it opt out of tool use and reply with text (ask for clarification / raise a
    # concern) on the bare meta prompt, so the agent loop exits without editing.
    if tools and _is_ollama_model(model):
        completion_kwargs["tools"] = tools

    # Route ollama.com cloud models to the OpenAI-compatible endpoint with the API key.
    if _is_ollama_model(model):
        completion_kwargs["api_base"] = OLLAMA_API_BASE
        completion_kwargs["api_key"] = os.getenv("OLLAMA_API_KEY")
        completion_kwargs["extra_body"] = {
            "reasoning_effort": os.getenv("OLLAMA_REASONING_EFFORT", "low")
        }

    # Prompt caching (Anthropic/Claude): the agentic loops (llm_withtools) re-send the whole growing
    # conversation every turn (O(N^2) input). Marking a cache breakpoint on the LAST message caches the
    # conversation prefix, so each subsequent turn re-reads it at ~10% of input cost instead of full price
    # (Anthropic auto-matches the longest cached prefix). Purely a BILLING optimization -- it does NOT change
    # the model's outputs. litellm forwards `cache_control` to the Anthropic API. Disable with
    # HYPERAGENTS_DISABLE_PROMPT_CACHE=1 for exact-token replication of the pre-caching runs.
    if (not os.getenv("HYPERAGENTS_DISABLE_PROMPT_CACHE")
            and ("claude" in model or "anthropic" in model)):
        cached = [dict(m) for m in completion_kwargs["messages"]]
        if cached and isinstance(cached[-1].get("content"), str):
            cached[-1] = {
                **cached[-1],
                "content": [{
                    "type": "text",
                    "text": cached[-1]["content"],
                    "cache_control": {"type": "ephemeral"},
                }],
            }
        completion_kwargs["messages"] = cached

    # gpt-oss via ollama intermittently returns an empty response; retry a few times.
    response_text = ""
    _attempts = 5 if _is_ollama_model(model) else 1
    for _attempt in range(_attempts):
        response = litellm.completion(**completion_kwargs)
        # Prompt-cache usage log (one line per LLM call). `read` = tokens served from cache (~10% cost);
        # `write` = tokens written to cache (~125% cost); grep the run logs for "[promptcache]" to see the
        # hit rate / savings. Guarded so it never breaks a call.
        try:
            _u = response.get('usage') if isinstance(response, dict) else getattr(response, 'usage', None)
            if _u is not None:
                _g = lambda k: (_u.get(k) if isinstance(_u, dict) else getattr(_u, k, None))
                print(f"[promptcache] input={_g('prompt_tokens')} write={_g('cache_creation_input_tokens')} "
                      f"read={_g('cache_read_input_tokens')} output={_g('completion_tokens')}", flush=True)
        except Exception:
            pass
        message = response['choices'][0]['message']  # pyright: ignore
        response_text = message['content'] or ""

        # Native-tool-calling models put the call in the `tool_calls` field, which
        # HyperAgents' TEXT parser (<json> blocks) can't see. gpt-oss returns EMPTY
        # content + tool_calls; Claude (Sonnet 5) returns PROSE content ALONGSIDE
        # tool_calls. In BOTH cases synthesize the <json> block from the native call
        # and append it to any prose, so check_for_tool_uses() finds it (else the
        # agent loop exits after the model's planning preamble, doing nothing).
        tool_calls = message.get('tool_calls') if isinstance(message, dict) else getattr(message, 'tool_calls', None)
        if tool_calls:
            tc = tool_calls[0]
            fn = tc['function'] if isinstance(tc, dict) else tc.function
            name = fn['name'] if isinstance(fn, dict) else fn.name
            raw_args = fn['arguments'] if isinstance(fn, dict) else fn.arguments
            try:
                args_obj = json.loads(raw_args) if isinstance(raw_args, str) else raw_args
            except (json.JSONDecodeError, TypeError):
                args_obj = raw_args
            json_block = (
                '<json>\n{"tool_name": ' + json.dumps(name)
                + ', "tool_input": ' + json.dumps(args_obj) + '}\n</json>'
            )
            response_text = (
                response_text.rstrip() + "\n" + json_block
                if response_text.strip()
                else json_block
            )

        # DeepSeek (v4) emits tool calls in its own DSML markup as TEXT rather than a
        # native tool_calls field or the JSON <json> block HyperAgents parses, e.g.
        #   <｜DSML｜invoke name="editor"><｜DSML｜parameter name="command">view</｜..｜parameter>
        #   <｜DSML｜parameter name="path">/x</｜..｜parameter></｜DSML｜invoke>
        # (Anthropic-style invoke/parameter with DeepSeek delimiters). If the text carries
        # such an invoke but no already-parseable <json>{...}</json> tool block, synthesize
        # one so check_for_tool_uses() finds it (else the agent loop exits doing nothing).
        if "invoke" in response_text and not re.search(
            r"<json>\s*\{.*?\}\s*</json>", response_text, re.DOTALL
        ):
            im = re.search(
                r'invoke\s+name="([^"]+)"\s*>(.*?)</[^>]*?invoke>', response_text, re.DOTALL
            )
            if im:
                name = im.group(1)
                params = {
                    pm.group(1): pm.group(2).strip()
                    for pm in re.finditer(
                        r'parameter\s+name="([^"]+)"[^>]*?>(.*?)</[^>]*?parameter>',
                        im.group(2),
                        re.DOTALL,
                    )
                }
                json_block = (
                    '<json>\n{"tool_name": ' + json.dumps(name)
                    + ', "tool_input": ' + json.dumps(params) + '}\n</json>'
                )
                response_text = response_text.rstrip() + "\n" + json_block

        if response_text.strip():
            break

    new_msg_history.append({"role": "assistant", "content": response_text})

    # Convert content to text, compatible with MetaGen API
    new_msg_history = [
        {**msg, "text": msg.pop("content")} if "content" in msg else msg
        for msg in new_msg_history
    ]

    return response_text, new_msg_history, {}


if __name__ == "__main__":
    msg = 'Hello there!'
    models = [
        ("CLAUDE_MODEL", CLAUDE_MODEL),
        ("CLAUDE_HAIKU_MODEL", CLAUDE_HAIKU_MODEL),
        ("CLAUDE_35NEW_MODEL", CLAUDE_35NEW_MODEL),
        ("OPENAI_MODEL", OPENAI_MODEL),
        ("OPENAI_MINI_MODEL", OPENAI_MINI_MODEL),
        ("OPENAI_O3_MODEL", OPENAI_O3_MODEL),
        ("OPENAI_O3MINI_MODEL", OPENAI_O3MINI_MODEL),
        ("OPENAI_O4MINI_MODEL", OPENAI_O4MINI_MODEL),
        ("OPENAI_GPT52_MODEL", OPENAI_GPT52_MODEL),
        ("OPENAI_GPT5_MODEL", OPENAI_GPT5_MODEL),
        ("OPENAI_GPT5MINI_MODEL", OPENAI_GPT5MINI_MODEL),
        ("GEMINI_3_MODEL", GEMINI_3_MODEL),
        ("GEMINI_MODEL", GEMINI_MODEL),
        ("GEMINI_FLASH_MODEL", GEMINI_FLASH_MODEL),
    ]
    for name, model in models:
        print(f"\n{'='*50}")
        print(f"Testing {name}: {model}")
        print('='*50)
        try:
            output_msg, msg_history, info = get_response_from_llm(msg, model=model)
            print(f"OK: {output_msg[:100]}...")
        except Exception as e:
            print(f"FAIL: {str(e)[:200]}")
