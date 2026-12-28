# Standard Library Packages
from collections.abc import Sequence

# Local Project
from src.core.config import settings

from .base import DecisionsClient
from .cascading import CascadingDecisionsClient


def build_decisions_client_pool() -> list[DecisionsClient]:
    """Builds one OpenRouter Decisions client per configured API key."""
    return [
        DecisionsClient(api_key=api_key, base_url=settings.openrouter_base_url)
        for api_key in settings.openrouter_keys
    ]


def build_cascading_decisions_client(
    clients: Sequence[DecisionsClient] | None = None,
) -> CascadingDecisionsClient:
    """Builds a CascadingDecisionsClient over the configured OpenRouter key pool."""
    return CascadingDecisionsClient(
        clients if clients is not None else build_decisions_client_pool()
    )
