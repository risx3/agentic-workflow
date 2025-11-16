import os
from crewai import LLM


def _truthy(val: str | None) -> bool:
    if val is None:
        return False
    return val.strip().lower() in ("1", "true", "yes", "on")


def build_llm() -> LLM:
    """Build a shared LLM instance based on env configuration.

    Priority:
    1) If ENABLE_CLAUDE_SONNET_4_5=true, use `claude-4-5-sonnet` (if accessible).
    2) Else if MODEL_NAME is set, use it.
    3) Else default to `claude-3-5-sonnet-20240620`.

    Provider defaults to `anthropic` but can be changed via MODEL_PROVIDER.
    API key is read from the provider-appropriate env var (e.g., ANTHROPIC_API_KEY).
    """
    provider = os.getenv("MODEL_PROVIDER", "anthropic").strip().lower()

    # Decide model name
    model_name = os.getenv("MODEL_NAME")
    # Only enforce Claude 4.5 toggle when provider is Anthropic
    if provider == "anthropic" and _truthy(os.getenv("ENABLE_CLAUDE_SONNET_4_5")):
        model_name = "claude-4-5-sonnet"
    # Sensible defaults per provider
    if not model_name:
        if provider == "openai":
            model_name = "gpt-4o"
        else:
            model_name = "claude-3-5-sonnet-20240620"

    # Normalize model reference as provider-prefixed unless already namespaced
    full_model = model_name if "/" in model_name else f"{provider}/{model_name}"

    # Pick API key env for provider
    provider_key_env_map = {
        "anthropic": "ANTHROPIC_API_KEY",
        "openai": "OPENAI_API_KEY",
        "groq": "GROQ_API_KEY",
    }
    api_key_env = provider_key_env_map.get(provider)
    api_key = os.getenv(api_key_env) if api_key_env else None

    kwargs = {"model": full_model}
    if api_key:
        kwargs["api_key"] = api_key

    return LLM(**kwargs)
