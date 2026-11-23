
"""Fusão transparente de achados para priorização de revisão humana."""

from __future__ import annotations


def build_alerts(
    vitals=None,
    audio=None,
    video=None,
) -> list[dict]:

    alerts = []

    # 1. Alertas dos sinais vitais
    if vitals is not None:
        for _, row in vitals.iterrows():
            if bool(row.get("is_anomaly", False)):
                alerts.append({
                    "source": "sinais_vitais",
                    "severity": "revisao_prioritaria",
                    "description": str(
                        row.get("anomaly_reason") or "anomalia detectada"
                    ),
                    "timestamp": str(row.get("timestamp", "")),
                })

    # 2. Alertas do áudio
    if isinstance(audio, dict):
        critical_terms = audio.get("critical_terms") or []

        if critical_terms:
            alerts.append({
                "source": "audio",
                "severity": "revisao_prioritaria",
                "description": (
                    "Termos identificados: "
                    + ", ".join(map(str, critical_terms))
                ),
            })

    # 3. Alertas do vídeo
    if isinstance(video, dict):
        events = video.get("events") or []

        if events:
            alerts.append({
                "source": "video",
                "severity": "revisao",
                "description": "; ".join(map(str, events)),
            })

    # 4. Ordenação: alertas prioritários primeiro
    priority = {
        "revisao_prioritaria": 0,
        "revisao": 1,
    }

    alerts.sort(
        key=lambda alert: priority.get(
            alert["severity"], 99
        )
    )

    return alerts
