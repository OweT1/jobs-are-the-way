# Standard Library Packages
from enum import Enum


# --- Decisions Client Model Enums --- #
class OpenRouterDecisionModels(Enum):
    PPLX_DECIDER = "perplexity/pplx-decider-v1.3:free"
    PPLX_DECIDER_FLASH = "perplexity/pplx-decider-flash-v1.3:free"


DEFAULT_DECISION_MODELS = [
    OpenRouterDecisionModels.PPLX_DECIDER.value,
    OpenRouterDecisionModels.PPLX_DECIDER_FLASH.value,
]
