"""Configurações locais da Fase 4; nenhuma credencial de nuvem é necessária."""
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "results" / "fase4"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
YOLO_MODEL_PATH = os.getenv("YOLO_MODEL_PATH")
SENTIMENT_MODEL = os.getenv(
    "SENTIMENT_MODEL", "Horizon-Labs/multilingual-sentiment-small"
)
