import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]

load_dotenv(ROOT / ".env")

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL")
LLM_MODEL = os.getenv("LLM_MODEL")

if not LLM_API_KEY:
    raise RuntimeError("请在 .env 中配置 LLM_API_KEY")

if not LLM_MODEL:
    raise RuntimeError("请在 .env 中配置 LLM_MODEL")