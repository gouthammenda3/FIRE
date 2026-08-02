# Langfuse Tracking

Centralized Langfuse setup for the FIRE project. All LLM calls should
route through this package so token usage and cost are tracked consistently
from the very first call site onward.

## Files

| File | Purpose |
|---|---|
| `client.py` | Owns the single `Langfuse()` client instance. Reads keys/host from env vars. |
| `tracker.py` | `traced_llm_call` decorator — wrap any LLM-calling function with it to auto-report tokens/cost. |
| `__init__.py` | Public exports: `langfuse_client`, `traced_llm_call`. |

## Setup
1. Copy `.env.example` (project root) to `.env` and fill in your keys from
   https://cloud.langfuse.com (Settings → API Keys).
2. `pip install -r requirements.txt`

## Usage
Import the decorator wherever a new LLM call is added, and have that
function return `(output_text, input_tokens, output_tokens)`:

```python
from langfuse_tracking import traced_llm_call

@traced_llm_call(model="gpt-4o-mini")
def call_openai(prompt: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    choice = response.choices[0].message.content
    usage = response.usage
    return choice, usage.prompt_tokens, usage.completion_tokens
```

Every call wrapped this way creates a Langfuse generation with token
usage attached, so cost is computed automatically in the dashboard.

## Rules (keep tracking coverage at 100%)
- Never instantiate `Langfuse()` outside `client.py`.
- Every new LLM call site must be wrapped with `traced_llm_call`
  (or nested under an `@observe()`-decorated function) in the **same
  commit** it's introduced in — not as a follow-up cleanup task.
- If a new provider needs different usage-extraction logic, add a
  small adapter function in `tracker.py`, not inline at the call site.

