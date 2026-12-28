# Standard Library Packages
from typing import Any, Literal

# Third Party Packages
from pydantic import BaseModel, ConfigDict, Field

# Local Project
from src.constants import JOB_CATEGORIES


# --- LLM Output Formats --- #
class JobCategoryOutput(BaseModel):
    job_category: Literal[*JOB_CATEGORIES]


class ResponseOutput(BaseModel):
    JOB_CATEGORY: str = Field(
        ..., description=f"Category of Job. Must strictly fall under {JOB_CATEGORIES}"
    )
    REASONING: str = Field(..., description="Reasoning for Job Category choice.")


# --- Decisions Models --- #
class DecisionQuestion(BaseModel):
    model_config = ConfigDict(extra="allow")

    type: str
    instructions: str
    criteria: dict[str, str] | list[str] | None = None
    choices: list[str] | None = None


class DecisionAnswerBase(BaseModel):
    model_config = ConfigDict(extra="allow")

    confidence: float | None = None
    probabilities: dict[str, float] | None = None
    legend: dict[str, str] | None = None


class NoulAnswer(DecisionAnswerBase):
    type: Literal["noul"]
    noul: float


class ChoiceAnswer(DecisionAnswerBase):
    type: Literal["choice"]
    choice: str


class ScoreAnswer(DecisionAnswerBase):
    type: Literal["score"]
    score: float


DecisionAnswer = NoulAnswer | ChoiceAnswer | ScoreAnswer


class DecisionAnswerError(RuntimeError):
    """Raised when a decision response is missing or has an unexpected answer."""


class DecisionUsage(BaseModel):
    model_config = ConfigDict(extra="allow")

    input_tokens: int
    output_tokens: int
    cost: float
    input_tokens_details: dict[str, Any] = Field(default_factory=dict)


class DecisionResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    model: str
    provider: str
    answers: dict[str, DecisionAnswer]
    usage: DecisionUsage | None = None

    def get_answer(
        self, name: str, answer_type: Literal["noul", "choice", "score"]
    ) -> DecisionAnswer:
        answer = self.answers.get(name)
        if answer is None or answer.type != answer_type:
            raise DecisionAnswerError(
                f"Decision question {name!r} did not return a {answer_type!r} answer; route to a human"
            )
        return answer
