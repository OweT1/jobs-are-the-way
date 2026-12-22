# Standard Library Packages
from enum import Enum

# Local Project
from src.constants import DEFAULT_DECISIONS_MODELS


# --- Decisions Client Model Enums --- #
class OpenRouterDecisionModels(Enum):
    PPLX_DECIDER = "perplexity/pplx-decider-v1.3:free"
    RAVEN_1 = "langchain/raven-1:free"
    PPLX_DECIDER_FLASH = "perplexity/pplx-decider-flash-v1.3:free"


DEFAULT_DECISION_MODELS = list(DEFAULT_DECISIONS_MODELS)
