# Standard Library Packages
from typing import Any, Literal

# Third Party Packages
from pydantic import BaseModel, ConfigDict, Field


class DecisionQuestion(BaseModel):
    model_config = ConfigDict(extra="allow")

    type: str
    instructions: str
    criteria: list[str] | None = None
    choices: list[str] | None = None


class NoulAnswer(BaseModel):
    type: Literal["noul"]
    noul: float
    confidence: float


class ChoiceAnswer(BaseModel):
    type: Literal["choice"]
    choice: str
    probabilities: dict[str, float] = Field(default_factory=dict)
    confidence: float


class ScoreAnswer(BaseModel):
    type: Literal["score"]
    score: float
    probabilities: dict[str, float] = Field(default_factory=dict)
    confidence: float


DecisionAnswer = NoulAnswer | ChoiceAnswer | ScoreAnswer


class DecisionUsage(BaseModel):
    input_tokens: int
    output_tokens: int
    cost: float
    input_tokens_details: dict[str, Any] = Field(default_factory=dict)


class DecisionResponse(BaseModel):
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
            raise RuntimeError(
                f"Decision question {name!r} did not return a {answer_type!r} answer; route to a human"
            )
        return answer
