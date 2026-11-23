import pandas as pd
import pytest
import json
import sys

from src.fase4 import cli

from src.fase4.anomaly import detect_vital_anomalies
from src.fase4.audio import CRITICAL_TERMS
from src.fase4.fusion import build_alerts



def test_detects_rule_based_vital_outlier():
    data = pd.DataFrame([
        {"timestamp": "t1", "heart_rate": 72, "systolic_bp": 118, "spo2": 98, "temperature": 36.6},
        {"timestamp": "t2", "heart_rate": 132, "systolic_bp": 178, "spo2": 88, "temperature": 38.7},
        {"timestamp": "t3", "heart_rate": 75, "systolic_bp": 120, "spo2": 97, "temperature": 36.7},
    ])
    result = detect_vital_anomalies(data)
    assert bool(result.loc[1, "is_anomaly"])
    assert "SpO2" in result.loc[1, "anomaly_reason"]


def test_rejects_missing_vital_columns():
    with pytest.raises(ValueError, match="Colunas ausentes"):
        detect_vital_anomalies(pd.DataFrame([{"heart_rate": 70}]))


def test_rejects_non_numeric_vitals():
    data = pd.DataFrame([{"heart_rate": "x", "systolic_bp": 120, "spo2": 98, "temperature": 36.5}])
    with pytest.raises(ValueError, match="ausentes ou não numéricos"):
        detect_vital_anomalies(data)


def test_audio_alert_from_critical_term():
    alerts = build_alerts(audio={"critical_terms": ["falta de ar"]})
    assert len(alerts) == 1
    assert alerts[0]["source"] == "audio"


def test_fusion_combines_modalities():
    vitals = detect_vital_anomalies(pd.DataFrame([
        {"timestamp": "t1", "heart_rate": 130, "systolic_bp": 170, "spo2": 90, "temperature": 38.5}
    ]))
    alerts = build_alerts(vitals=vitals, audio={"critical_terms": ["dor no peito"]},
                          video={"events": ["movimento irregular"]})
    sources = {alert["source"] for alert in alerts}
    assert sources == {"sinais_vitais", "audio", "video"}


def test_critical_term_dictionary_is_available():
    assert "falta de ar" in CRITICAL_TERMS

def test_cli_continua_audio_quando_sinais_vitais_falham(
    monkeypatch, tmp_path
):
    arquivo_inexistente = tmp_path / "arquivo_inexistente.csv"
    output_dir = tmp_path / "results"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "fase4",
            "--vitals",
            str(arquivo_inexistente),
            "--audio",
            "audio_teste.wav",
        ],
    )

    monkeypatch.setattr(cli, "OUTPUT_DIR", output_dir)

    monkeypatch.setattr(
        cli,
        "analyze_audio",
        lambda path, sentiment=False: {
            "critical_terms": ["falta de ar"]
        },
    )

    cli.main()

    resultado_path = output_dir / "multimodal_result.json"
    assert resultado_path.exists()

    resultado = json.loads(
        resultado_path.read_text(encoding="utf-8")
    )

    assert len(resultado["errors"]) == 1
    assert resultado["errors"][0]["source"] == "sinais_vitais"

    assert resultado["audio"]["critical_terms"] == ["falta de ar"]

    historicos = list((output_dir / "history").glob("*.json"))
    assert len(historicos) == 1
