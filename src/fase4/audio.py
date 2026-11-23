"""Transcrição local com Whisper e análise textual opcional com Transformers."""
from pathlib import Path
import wave

from .config import SENTIMENT_MODEL

CRITICAL_TERMS = [
    "falta de ar", "dor no peito", "tontura", "desmaio", "sangramento",
    "fraqueza", "dor intensa", "dificuldade para respirar", "visão turva",
]


def _duration(path: Path):
    try:
        with wave.open(str(path), "rb") as wav:
            return wav.getnframes() / float(wav.getframerate())
    except (wave.Error, EOFError, OSError):
        return None


def _analyze_sentiment(text: str):
    if not text.strip():
        return None
    try:
        from transformers import pipeline
    except ImportError:
        return {"status": "indisponivel", "reason": "Instale as dependências: poetry install --extras nlp"}
    classifier = pipeline("text-classification", model=SENTIMENT_MODEL, device=-1)
    result = classifier(text[:2000], truncation=True, max_length=512)[0]
    return {"label": result["label"], "score": float(result["score"]), "model": SENTIMENT_MODEL}


def analyze_audio(audio_path: str, language: str = "pt", model_name: str = "base", sentiment: bool = False) -> dict:
    path = Path(audio_path)
    if not path.is_file():
        raise FileNotFoundError(path)
    try:
        import whisper
    except ImportError as exc:
        raise RuntimeError("Whisper não instalado. Execute: poetry install --extras audio") from exc

    model = whisper.load_model(model_name)
    transcription = model.transcribe(str(path), language=language, fp16=False)
    transcript = transcription.get("text", "").strip()
    normalized = transcript.casefold()
    terms = [term for term in CRITICAL_TERMS if term in normalized]
    sentiment_result = None
    if sentiment and transcript:
        try:
            sentiment_result = _analyze_sentiment(transcript)
        except Exception as exc:
            sentiment_result = {"status": "erro", "reason": str(exc)}

    return {
        "file": path.name,
        "duration_seconds": _duration(path),
        "transcript": transcript,
        "language": transcription.get("language", language),
        "critical_terms": terms,
        "sentiment": sentiment_result,
        "provider": "Whisper executado localmente",
        "voice_note": "Transcrição não diagnostica fadiga, disartria ou qualquer condição clínica.",
        "privacy_note": "Inferência local; o primeiro download dos pesos requer internet.",
    }
