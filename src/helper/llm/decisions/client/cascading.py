# Standard Library Packages
from collections.abc import Sequence
from typing import Any

# Third Party Packages
from loguru import logger

# Local Project
from src.errors import is_rate_limit_error
from src.helper.llm.decisions.constants import DEFAULT_DECISION_MODELS
from src.helper.llm.decisions.models import DecisionAnswerError, DecisionResponse

from .base import DecisionsClient


class CascadingDecisionsClient:
    """Coordinates multiple OpenRouter Decisions clients, each with its own API key.

    Clients are tried in order per call, using the model supplied by the caller.
    Only rate-limit / quota errors fail over to the next key; other errors
    propagate immediately. Model-tier fallback is handled separately by
    `get_decisions_cascade`, matching the LLM client's two-layer design.
    """

    def __init__(self, clients: Sequence[DecisionsClient]):
        if not clients:
            raise ValueError("CascadingDecisionsClient requires at least one client.")
        self.clients = clients

    async def get_decisions(
        self,
        state: str | list[dict[str, Any]] | dict[str, Any],
        questions: dict[str, Any],
        model: str,
    ) -> DecisionResponse:
        last_exception = None
        for client in self.clients:
            try:
                return await client.get_decisions(state=state, questions=questions, model=model)
            except Exception as e:
                if not is_rate_limit_error(e):
                    raise
                last_exception = e
                logger.warning(
                    "Rate limited on {} with model {} ({}). Trying next client...",
                    client,
                    model,
                    e,
                )
        raise last_exception

    async def aclose(self) -> None:
        for client in self.clients:
            await client.aclose()

    def __repr__(self) -> str:
        return f"CascadingDecisionsClient(clients={len(self.clients)})"


async def get_decisions_cascade(
    client: DecisionsClient | CascadingDecisionsClient,
    state: str | list[dict[str, Any]] | dict[str, Any],
    questions: dict[str, Any],
    models: Sequence[str] | None = None,
) -> DecisionResponse:
    """Try each model in order until one returns a valid decisions response."""
    last_exception = None
    for model in models if models is not None else DEFAULT_DECISION_MODELS:
        try:
            return await client.get_decisions(state=state, questions=questions, model=model)
        except DecisionAnswerError:
            raise
        except Exception as e:
            last_exception = e
            logger.warning(
                "Decisions model {} errored out due to {}. Trying the next model...",
                model,
                e,
            )
    if last_exception is not None:
        raise last_exception
    raise RuntimeError("No decisions models configured.")
