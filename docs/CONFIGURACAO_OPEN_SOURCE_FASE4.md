# Configuração Open Source — Fase 4

## Requisitos

- Windows 10/11 64-bit
- Python 3.13 (ambiente validado com Python 3.13.2)
- Poetry 2.x (ambiente validado com Poetry 2.5.1)
- Git
- FFmpeg instalado e disponível no PATH para decodificar formatos além de WAV. No Windows, instale uma distribuição confiável do FFmpeg e confirme com `ffmpeg -version`.
- Espaço livre: reserve alguns GB para PyTorch e pesos dos modelos.

## Instalação modular

Na raiz do projeto:

```bash
poetry env use "C:/Users/SEU_USUARIO/AppData/Local/Programs/Python/Python313/python.exe"
poetry lock
poetry install --extras audio
```

Vídeo e pose:

```bash
poetry install --extras video
```

Classificação textual opcional:

```bash
poetry install --extras nlp
```

Todas as modalidades:

```bash
poetry install --extras multimodal
```

A instalação do Whisper inclui PyTorch e pode demorar. O primeiro uso baixa os pesos do modelo. Não há chaves de API nem cobrança por requisição. O download inicial dos pacotes/modelos exige internet; a inferência é local depois do download.

## Testes

Para executar a suíte de testes:

```bash
poetry run python -m pytest -v
```

Resultado da última execução:

```text
32 passed in 7.03s
```

## Demonstração de sinais vitais (dados sintéticos)

```bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv
```

## Áudio

```bash
poetry run python -m src.fase4.cli --audio caminho/consulta.wav
```

Para classificação textual opcional:

```bash
poetry run python -m src.fase4.cli --audio caminho/consulta.wav --sentiment
```

## Vídeo

```bash
poetry run python -m src.fase4.cli --video caminho/sessao.mp4
```

Para não tentar MediaPipe:

```bash
poetry run python -m src.fase4.cli --video caminho/sessao.mp4 --skip-pose
```

## Fluxo multimodal

```bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv --audio caminho/consulta.wav --video caminho/sessao.mp4
```

## Saídas geradas

Os resultados são gravados em `results/fase4/`.

- `multimodal_result.json`: resultado consolidado da execução, incluindo modalidades processadas, alertas, erros e aviso de uso acadêmico.
- `vitals_analysis.csv`: análise dos sinais vitais, quando essa modalidade é executada com sucesso.
- `history/`: diretório com um arquivo JSON individual para cada execução.

O sistema permite o tratamento independente de falhas: se uma modalidade apresentar erro, as demais podem continuar sendo processadas.

Os alertas são consolidados por regras de fusão, com priorização dos casos que exigem revisão.

## Privacidade e segurança

Use somente dados sintéticos, públicos autorizados ou devidamente anonimizados. Não coloque dados identificáveis de pacientes no Git. O processamento local não elimina a responsabilidade de proteger arquivos, backups e dispositivos.