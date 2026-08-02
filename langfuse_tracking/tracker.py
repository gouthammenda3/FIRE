"""
Provider-agnostic helpers for instrumenting LLM calls with Langfuse.
As real LLM call sites get added to the project, wrap them with
`traced_llm_call` instead of calling the Langfuse SDK inline elsewhere.
This keeps tracing conventions (naming, usage reporting) in one place.
"""
from functools import wraps
from .client import langfuse_client


def traced_llm_call(model: str):
    """
    Decorator for a function that calls an LLM.

    The wrapped function must return a tuple of:
        (output_text, input_tokens, output_tokens)

    Example:
        @traced_llm_call(model="gpt-4o-mini")
        def call_openai(prompt: str):
            ...
            return output_text, input_tokens, output_tokens
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            prompt_input = kwargs.get("prompt") or (args[0] if args else None)
            with langfuse_client.start_as_current_observation(
                as_type="generation",
                name=fn.__name__,
                model=model,
                input=prompt_input,
            ) as generation:
                output_text, input_tokens, output_tokens = fn(*args, **kwargs)
                generation.update(
                    output=output_text,
                    usage_details={"input": input_tokens, "output": output_tokens},
                )
                return output_text
        return wrapper
    return decorator
