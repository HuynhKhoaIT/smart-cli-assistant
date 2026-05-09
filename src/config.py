from pydantic import BaseModel
from pathlib import Path
import yaml
import os
from dotenv import load_dotenv

load_dotenv()


class LLMConfig(BaseModel):
    model: str = "gpt-5.4-nanp"
    temperature: float = 0.7
    max_completion_okens: int = 1024


class MemoryConfig(BaseModel):
    keep_recent_messages: int = 6
    max_context_tokens: int = 4000


class SecurityConfig(BaseModel):
    enable_input_filter: bool = True
    enable_output_filter: bool = True
    max_input_length: int = 2000


class StorageConfig(BaseModel):
    notes_file: str = "data/notes.json"
    reminders_file: str = "data/reminders.json"


class AppConfig(BaseModel):
    app_name: str = "Smart CLI Assistant"
    version: str = "1.0.0"
    api_key: str
    llm: LLMConfig
    memory: MemoryConfig
    security: SecurityConfig
    storage: StorageConfig


def load_config(config_path: str = "config.yaml") -> AppConfig:
    """Load config từ YAML và env."""
    with open(config_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY không có trong .env")
    
    return AppConfig(
        app_name=data["app"]["name"],
        version=data["app"]["version"],
        api_key=api_key,
        llm=LLMConfig(**data["llm"]),
        memory=MemoryConfig(**data["memory"]),
        security=SecurityConfig(**data["security"]),
        storage=StorageConfig(**data["storage"]),
    )