from metagpt.config import CONFIG, NotConfiguredException
from metagpt.provider.openai_api import OpenAIGPTAPI


def LLM() -> OpenAIGPTAPI:
    """Return the configured LLM client."""
    if not CONFIG.openai_api_key:
        raise NotConfiguredException("Set OPENAI_API_KEY in the environment or in config/key.yaml")
    return OpenAIGPTAPI()
