
"""Detecção demonstrativa de anomalias em séries de sinais vitais."""
from __future__ import annotations

import pandas as pd
from sklearn.ensemble import IsolationForest

VITAL_COLUMNS = [
    "heart_rate",
    "systolic_bp",
    "spo2",
    "temperature",
]


def detect_vital_anomalies(
    data: pd.DataFrame,
    contamination: float = 0.08,
) -> pd.DataFrame:

    if not 0 < contamination <= 0.5:
        raise ValueError("contamination deve estar entre 0 e 0.5.")

    missing = [c for c in VITAL_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(f"Colunas ausentes: {', '.join(missing)}")

    frame = data.copy()
    numeric = frame[VITAL_COLUMNS].apply(
        pd.to_numeric,
        errors="coerce",
    )

    if numeric.isna().any().any():
        raise ValueError(
            "Sinais vitais possuem valores ausentes ou não numéricos."
        )

    # Limites ilustrativos, não critérios clínicos.
    frame["rule_flags"] = numeric.apply(
        lambda r: "; ".join([
            flag
            for flag, condition in [
                (
                    "frequência cardíaca fora da faixa demonstrativa",
                    not 50 <= r.heart_rate <= 110,
                ),
                (
                    "pressão sistólica fora da faixa demonstrativa",
                    not 90 <= r.systolic_bp <= 160,
                ),
                (
                    "SpO2 abaixo do limite demonstrativo",
                    r.spo2 < 94,
                ),
                (
                    "temperatura fora da faixa demonstrativa",
                    not 35.5 <= r.temperature <= 38.0,
                ),
            ]
            if condition
        ]),
        axis=1,
    )

    model = IsolationForest(
        contamination=contamination,
        random_state=42,
    )

    frame["anomaly_score"] = model.fit_predict(numeric)

    statistical_anomaly = frame["anomaly_score"] == -1
    rule_anomaly = frame["rule_flags"] != ""

    frame["is_anomaly"] = statistical_anomaly | rule_anomaly

    frame["anomaly_reason"] = ""

    frame.loc[statistical_anomaly, "anomaly_reason"] = (
        "padrão multivariado atípico"
    )

    frame.loc[rule_anomaly, "anomaly_reason"] = frame.loc[
        rule_anomaly, "rule_flags"
    ]

    return frame
