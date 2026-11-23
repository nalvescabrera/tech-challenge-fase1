
"""CLI para executar a demonstração multimodal da Fase 4."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .anomaly import detect_vital_anomalies
from .audio import analyze_audio
from .config import OUTPUT_DIR
from .fusion import build_alerts
from .video import analyze_video


def main():
    parser = argparse.ArgumentParser(
        description="Tech Challenge Fase 4 - protótipo multimodal local"
    )
    parser.add_argument(
        "--vitals",
        help="CSV com timestamp, heart_rate, systolic_bp, spo2, temperature",
    )
    parser.add_argument("--audio", help="Arquivo de áudio")
    parser.add_argument("--video", help="Arquivo de vídeo")
    parser.add_argument("--skip-pose", action="store_true")
    parser.add_argument("--sentiment", action="store_true")

    args = parser.parse_args()

    if not any((args.vitals, args.audio, args.video)):
        parser.error(
            "Informe ao menos uma entrada: --vitals, --audio ou --video"
        )

    result = {
        "execution_id": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"),
        "vitals": None,
        "audio": None,
        "video": None,
        "alerts": [],
        "errors": [],
        "disclaimer": (
            "Protótipo acadêmico. Não utilizar para decisões clínicas "
            "ou atendimento real."
        ),
    }

    vitals = None
    audio = None
    video = None

    # Processamento independente dos sinais vitais
    if args.vitals:
        try:
            data = pd.read_csv(args.vitals)
            vitals = detect_vital_anomalies(data)
            result["vitals"] = vitals.to_dict(orient="records")
        except Exception as exc:
            result["errors"].append({
                "source": "sinais_vitais",
                "message": str(exc),
            })

    # Processamento independente do áudio
    if args.audio:
        try:
            audio = analyze_audio(
                args.audio,
                sentiment=args.sentiment,
            )
            result["audio"] = audio
        except Exception as exc:
            result["errors"].append({
                "source": "audio",
                "message": str(exc),
            })

    # Processamento independente do vídeo
    if args.video:
        try:
            video = analyze_video(
                args.video,
                use_pose=not args.skip_pose,
            )
            result["video"] = video
        except Exception as exc:
            result["errors"].append({
                "source": "video",
                "message": str(exc),
            })

    # Consolidação dos resultados disponíveis
    result["alerts"] = build_alerts(
        vitals=vitals,
        audio=audio,
        video=video,
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    target = OUTPUT_DIR / "multimodal_result.json"
    target.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, default=str),
        encoding="utf-8",
    )

    if vitals is not None:
        vitals.to_csv(
            OUTPUT_DIR / "vitals_analysis.csv",
            index=False,
        )

    # Histórico individual de cada execução
    history_dir = OUTPUT_DIR / "history"
    history_dir.mkdir(parents=True, exist_ok=True)

    history_file = history_dir / f"{result['execution_id']}.json"
    history_file.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, default=str),
        encoding="utf-8",
    )

    print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    print(f"\nResultado salvo em: {target}")
    print(f"Histórico salvo em: {history_file}")


if __name__ == "__main__":
    main()
