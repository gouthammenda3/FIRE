# FIRE

## Overview
This is the FIRE project. This README is a living document — it gets
updated as the project grows, so it always reflects the current state
of the codebase and setup instructions.

## Project Structure
```
FIRE/
├── main.py                   # Entry point
├── requirements.txt          # Python dependencies
├── .env.example              # Template for required environment variables
├── .gitignore
└── langfuse_tracking/        # Centralized LLM observability (Langfuse)
    ├── __init__.py
    ├── client.py              # Langfuse client singleton
    ├── tracker.py              # traced_llm_call decorator for instrumenting LLM calls
    └── README.md               # Detailed usage docs for this package
```

## Setup
1. Create/activate a virtual environment.
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your credentials:
   ```powershell
   Copy-Item .env.example .env
   ```
4. Get Langfuse API keys from https://cloud.langfuse.com (Settings → API Keys)
   and paste them into `.env`.

## LLM Observability (Langfuse)
Token usage and LLM call cost are tracked via the [`langfuse_tracking`](./langfuse_tracking/README.md)
package. **Every LLM call added to this project must be routed through
that package's `traced_llm_call` decorator (or nested under an
`@observe()`-decorated function) in the same commit it's introduced.**
This keeps cost/usage tracking coverage at 100% instead of retrofitting
it later. See [`langfuse_tracking/README.md`](./langfuse_tracking/README.md)
for usage details.

## Status
- ✅ Langfuse tracking infrastructure set up (client + `traced_llm_call`
  wrapper) and smoke-tested — confirmed the decorator correctly calls
  the wrapped function and attempts to export a trace (a `401` is
  expected until real keys are added to `.env`).
- ⏳ No LLM provider integrated into `main.py` yet — this section will
  be updated once one is added.

## Roadmap
This section will be updated as features are added:
- [ ] Pick and integrate an LLM provider (OpenAI / Anthropic / other)
- [ ] Wire first real LLM call through `traced_llm_call`
- [ ] Add cost/usage dashboards or alerts in Langfuse
build something MEANINGFUL before it's too late
