# Standard Library Packages
from collections.abc import Sequence

# Third Party Packages
from loguru import logger

# Local Project
from src.constants import JOB_CATEGORIES
from src.helper.llm.decisions.client import CascadingDecisionsClient, DecisionsClient
from src.helper.llm.decisions.constants import DEFAULT_DECISION_MODELS
from src.helper.llm.decisions.models import DecisionAnswerError
from src.helper.llm.decisions.prompts import get_category_decision_question


async def get_job_category_decision(
    client: DecisionsClient | CascadingDecisionsClient,
    job_details: str,
    models: Sequence[str] | None = None,
) -> str:
    """Classify a job via the OpenRouter decisions API, failing closed on refusal."""
    question = get_category_decision_question()
    last_exception = None
    for model in models if models is not None else DEFAULT_DECISION_MODELS:
        try:
            response = await client.get_decisions(
                state=job_details,
                questions={"job_category": question},
                model=model,
            )
            answer = response.get_answer("job_category", "choice")
            if answer.choice not in JOB_CATEGORIES:
                raise DecisionAnswerError(
                    f"Decision returned invalid job category {answer.choice!r}; route to a human"
                )
            return answer.choice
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
