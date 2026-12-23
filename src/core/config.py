# Standard Library Packages
from enum import Enum
from functools import lru_cache  # noqa
from typing import Literal

# Third Party Packages
from dotenv import load_dotenv
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Local Project
from src.constants import DEFAULT_DECISIONS_MODELS

load_dotenv()


class Environment(Enum):
    LOCAL: str = "LOCAL"
    DEV: str = "DEV"
    PROD: str = "PROD"


DEFAULT_ENVIRONMENT = Environment.DEV.value
ENVIRONMENTS = [env.value for env in Environment]

DEFAULT_LOCATION = "Singapore"

DEFAULT_BIG_TECH_COMPANIES = (
    "apple,google,google deepmind,meta,microsoft,netflix,amazon,amazon.com,"
    "amazon web services (aws),databricks,snowflake,autodesk,ibm,sap,bloomberg,"
    "tesla,oracle,salesforce,adobe,workday,atlassian,airbnb,spotify,"
    "mongodb,confluent,elastic,gitlab,hashicorp,cursor,openai,anthropic,duckduckgo,"
    "stripe,wise,mastercard,visa,revolut,airwallex,paypal,"
    "palantir technologies,coinbase,adyen,circle,"
    "govtech singapore,open government products,"
    "gic,temasek,temasek trust,temasek foundation,"
    "goldman sachs,jpmorganchase,bank of america,millennium,ubs,"
    "hudson river trading,hudson singapore,jane street,citadel securities,citadel,"
    "two sigma,optiver,jump trading,drw,tower research capital,point72,"
    "akuna capital,virtu financial,squarepoint,qube research & technologies,qrt,"
    "blackrock,blackstone"
)

DEFAULT_CHINA_TECH_COMPANIES = (
    "okx,plaud,binance,tiktok,bytedance,tencent,alibaba cloud,alibaba,"
    "ant group,alipay,huawei,huawei cloud,xiaomi,baidu,jd.com,jd,meituan,"
    "pinduoduo,pdd,netease,didi,kuaishou,bilibili,zhipu,zhipu ai,"
    "moonshot,moonshot ai,deepseek,minimax,sensetime,dji,byd,nio,xpeng,"
    "li auto,smic,lenovo,zte,oppo,vivo,iqiyi,weibo,honor,trip.com,ele.me"
)

DEFAULT_GOVERNMENT_COMPANIES = (
    "govtech singapore,government technology agency,"
    "a*star,agency for science technology and research,"
    "defence science and technology agency,dsta,csit,"
    "ministry of defence,mindef,ministry of health,moh,"
    "ministry of education,moe,ministry of finance,mof,"
    "ministry of trade and industry,mti,"
    "ministry of communications and information,mci,"
    "ministry of manpower,mom,ministry of home affairs,mha,"
    "ministry of foreign affairs,mfa,ministry of law,minlaw,"
    "ministry of national development,mnd,"
    "ministry of sustainability and the environment,mse,"
    "ministry of social and family development,msf,"
    "ministry of digital development and information,mddi,"
    "public service division,psd,"
    "smart nation and digital government office,sndgo,"
    "monetary authority of singapore,mas,"
    "infocomm media development authority,imda,"
    "singapore department of statistics,singstat,"
    "housing & development board,housing and development board,hdb,"
    "land transport authority,lta,"
    "national environment agency,nea,"
    "public utilities board,pub,"
    "inland revenue authority of singapore,iras,"
    "central provident fund board,cpf board,cpf,"
    "civil aviation authority of singapore,caas,"
    "singapore police force,"
    "national library board,nlb,"
    "government of singapore,singapore government"
)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Ignores extra env vars not defined here
    )

    environment_name: Literal[*ENVIRONMENTS] = DEFAULT_ENVIRONMENT
    openrouter_api_key: str
    openrouter_base_url: str

    hf_api_key: str
    hf_base_url: str

    # Optional comma-separated lists of additional keys (fallbacks/rotation).
    # Falls back to the single {provider}_api_key when left empty.
    openrouter_api_keys: str = ""
    hf_api_keys: str = ""

    categorization_backend: Literal["chat", "decisions"] = "chat"

    @field_validator("categorization_backend", mode="before")
    @classmethod
    def _default_categorization_backend(cls, value):
        return "chat" if value == "" else value

    # Comma-separated list of OpenRouter decisions models, tried in order.
    # Falls back to DEFAULT_DECISIONS_MODELS when left empty.
    decisions_models: str = ""

    @property
    def decisions_model_list(self) -> list[str]:
        models = self._parse_keys(self.decisions_models)
        return models or list(DEFAULT_DECISIONS_MODELS)

    @property
    def openrouter_keys(self) -> list[str]:
        keys = self._parse_keys(self.openrouter_api_keys)
        return keys or [self.openrouter_api_key]

    @property
    def hf_keys(self) -> list[str]:
        keys = self._parse_keys(self.hf_api_keys)
        return keys or [self.hf_api_key]

    @staticmethod
    def _parse_keys(raw: str) -> list[str]:
        return [key.strip() for key in raw.split(",") if key.strip()]

    # JobSpy
    default_location: str = DEFAULT_LOCATION

    # Comma-separated list of "big tech" companies for the Big Tech thread.
    # Override via the BIG_TECH_COMPANIES env var / GitHub Actions variable.
    big_tech_companies: str = DEFAULT_BIG_TECH_COMPANIES

    @property
    def big_tech_company_set(self) -> frozenset[str]:
        return frozenset(
            company.strip() for company in self.big_tech_companies.split(",") if company.strip()
        )

    # Comma-separated list of Chinese tech companies for the China Tech thread.
    # Override via the CHINA_TECH_COMPANIES env var / GitHub Actions variable.
    china_tech_companies: str = DEFAULT_CHINA_TECH_COMPANIES

    @property
    def china_tech_company_set(self) -> frozenset[str]:
        return frozenset(
            company.strip() for company in self.china_tech_companies.split(",") if company.strip()
        )

    # Comma-separated list of government employers for the Government thread.
    # Override via the GOVERNMENT_COMPANIES env var / GitHub Actions variable.
    government_companies: str = DEFAULT_GOVERNMENT_COMPANIES

    @property
    def government_company_set(self) -> frozenset[str]:
        return frozenset(
            company.strip() for company in self.government_companies.split(",") if company.strip()
        )

    # Telegram
    telegram_bot_api: str
    telegram_channel_id: str
    aiml_engineer_thread_id: str
    data_engineer_thread_id: str
    data_scientist_thread_id: str
    data_analyst_thread_id: str
    software_engineer_thread_id: str
    others_thread_id: str
    aiml_engineer_intern_thread_id: str
    data_engineer_intern_thread_id: str
    data_scientist_intern_thread_id: str
    data_analyst_intern_thread_id: str
    software_engineer_intern_thread_id: str
    others_intern_thread_id: str
    tech_prog_thread_id: str
    senior_tech_thread_id: str
    not_relevant_thread_id: str
    big_tech_thread_id: str
    china_tech_thread_id: str
    government_thread_id: str

    # Postgres
    postgres_db_url: str

    # Hours old
    hours_old: int
    enable_hours_old: int


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()
