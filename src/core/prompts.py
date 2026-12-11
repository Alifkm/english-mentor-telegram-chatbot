import src.core.env as env
from supabase import Client, create_client
from functools import lru_cache
from pathlib import Path

@lru_cache
def load_instruction(name: str):
    """Baca file instruksi berdasarkan nama file, contoh: load_instruction('agent-lead')"""

    path = env.INSTRUCTION_DIR / f"{name}.md"

    if not path.exists():
        raise FileNotFoundError(
            f"File instruction tidak ditemukan di: {path}\n"
            f"Cek nama file di {env.INSTRUCTION_DIR}"
        )

    return path.read_text(encoding="utf-8")




