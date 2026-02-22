from pathlib import Path

GPT_MODEL = "gpt-4o-mini"
OPENAI_KEY_PATH = 'openai-key'


def read_api_key(path: str = 'openai-key') -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File {path!r} non trovato")
    key = p.read_text(encoding='utf-8').strip()
    if not key:
        raise ValueError("Chiave vuota nel file")
    return key

from datapizza.clients.openai import OpenAIClient

api_key = read_api_key(OPENAI_KEY_PATH)
client = OpenAIClient(
        api_key=api_key,
        model=GPT_MODEL,
        #system_prompt="You are a helpful assistant",  # Optional
        #temperature=0.7  # Optional, controls randomness (0-2)
    )