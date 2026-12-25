# Standard Library Packages
from enum import Enum
from typing import Literal

# Third Party Packages
from pydantic import BaseModel

# Local Project
from src.constants import JOB_CATEGORIES


# --- LLM Client Model Enums --- #
class OpenRouterFreeModels(Enum):
    DEEPSEEK_R1 = "deepseek/deepseek-r1-0528:free"
    OPENAI_20B = "openai/gpt-oss-20b:free"
    OPENAI_120B = "openai/gpt-oss-120b:free"
    GEMINI = "google/gemini-2.0-flash-exp:free"
    NVIDIA_NEMO_35_SUPER_VL = "nvidia/nemotron-3.5-super-vl:free"
    NVIDIA_NEMO_3_ULTRA = "nvidia/nemotron-3-ultra-550b-a55b:free"
    NVIDIA_NEMO_35_LIGHTNING = "nvidia/nemotron-3.5-lightning:free"
    AVAILABLE = "openrouter/free"


DEFAULT_LLM_MODELS = (
    OpenRouterFreeModels.NVIDIA_NEMO_35_SUPER_VL.value,
    OpenRouterFreeModels.NVIDIA_NEMO_3_ULTRA.value,
    OpenRouterFreeModels.NVIDIA_NEMO_35_LIGHTNING.value,
    OpenRouterFreeModels.AVAILABLE.value,
)


class HuggingFaceFreeModels(Enum):
    DEEPSEEK = "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B:nscale"


# --- LLM Output Formats --- #
class JobCategoryOutput(BaseModel):
    job_category: Literal[*JOB_CATEGORIES]
