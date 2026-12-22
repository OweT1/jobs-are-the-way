# Standard Library Packages
from types import TracebackType
from typing import Any, Self

# Third Party Packages
import httpx
from loguru import logger
from pydantic import BaseModel

# Local Project
from src.core.config import settings
from src.helper.decisions.models import DecisionResponse
from src.helper.retry import decisions_retry_decorator


class DecisionsClient:
    def __init__(
        self,
        api_key: str = settings.openrouter_api_key,
        base_url: str = settings.openrouter_base_url,
    ):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            timeout=60.0,
        )

    @decisions_retry_decorator
    async def get_decisions(
        self,
        state: str,
        questions: dict[str, Any],
        model: str,
    ) -> DecisionResponse:
        logger.info("Calling OpenRouter decisions with model {}", model)

        payload = {
            "model": model,
            "state": state,
            "questions": {
                name: question.model_dump(exclude_none=True)
                if isinstance(question, BaseModel)
                else question
                for name, question in questions.items()
            },
        }

        try:
            response = await self.client.post("/decisions", json=payload)
            logger.info("Decisions response: {}", response.text)
            response.raise_for_status()
            return DecisionResponse.model_validate(response.json())
        except Exception as e:
            logger.error("Exception occurred: {}", e)
            raise RuntimeError(f"Decisions API error: {e}") from e

    async def aclose(self) -> None:
        await self.client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.aclose()
