
# Tech Challenge — Sistema Inteligente de Apoio à Saúde da Mulher

Projeto desenvolvido como parte do Tech Challenge, com foco na aplicação de inteligência artificial, aprendizado de máquina e análise de dados para apoiar o monitoramento e a identificação de possíveis alterações relacionadas à saúde da mulher.

## Sobre o Projeto

O projeto utiliza técnicas de ciência de dados e inteligência artificial para analisar informações relacionadas à saúde da mulher, buscando identificar padrões, anomalias e possíveis indicadores que mereçam atenção.

A solução foi desenvolvida em Python e organizada em etapas, contemplando análise exploratória de dados, treinamento e avaliação de modelos de Machine Learning, otimização de algoritmos, interpretação de resultados e monitoramento multimodal.

## Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook
- Poetry
- Pytest
- OpenCV
- MediaPipe
- Whisper
- Transformers

## Estrutura do Projeto

```text
tech-challenge/
│
├── data/
│   ├── processed/
│   ├── raw/
│   └── samples/
│
├── docs/
│   ├── CONFIGURACAO_OPEN_SOURCE_FASE4.md
│   ├── RELATORIO_TECNICO_FASE4.md
│   └── RESULTADOS_VALIDACAO.md
│
├── models/
│
├── notebooks/
│
├── reports/
│
├── results/
│
├── src/
│   ├── fase4/
│   │   ├── anomaly.py
│   │   ├── audio.py
│   │   ├── cli.py
│   │   ├── config.py
│   │   ├── fusion.py
│   │   └── video.py
│   │
│   ├── genetic/
│   ├── llm/
│   ├── config.py
│   ├── evaluation.py
│   ├── models.py
│   ├── monitoring.py
│   ├── pipeline.py
│   └── preprocessing.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── main.py
├── poetry.lock
├── pyproject.toml
└── README.md
```

## Fase 1 — Análise Exploratória e Modelagem

Nesta etapa, foram realizadas atividades de análise exploratória de dados (EDA), preparação dos dados e desenvolvimento de modelos de Machine Learning.

Foram utilizados conjuntos de dados relacionados ao câncer de mama, incluindo:

- Wisconsin Breast Cancer Dataset;
- SEER Breast Cancer Dataset.

As atividades contemplaram:

- Análise exploratória;
- Tratamento e preparação dos dados;
- Análise de variáveis;
- Treinamento de modelos;
- Avaliação de desempenho;
- Comparação de resultados.

## Fase 2 — Otimização de Modelos

Nesta etapa, foram exploradas técnicas de otimização para melhorar o desempenho dos modelos desenvolvidos.

As atividades incluíram:

- Algoritmos genéticos;
- Otimização de parâmetros;
- Comparação entre modelos;
- Avaliação de métricas;
- Geração de resultados e visualizações.

## Fase 3 — Inteligência Artificial e Interpretação

A terceira etapa ampliou o projeto com recursos de inteligência artificial e interpretação dos resultados.

Foram exploradas técnicas de:

- Integração com modelos de linguagem;
- Interpretação de resultados;
- Geração de explicações;
- Monitoramento;
- Análise de informações relacionadas à saúde da mulher.

## Fase 4 — Monitoramento Multimodal Open Source

A Fase 4 acrescenta um protótipo experimental de monitoramento multimodal, utilizando ferramentas open source e execução local.

A solução permite analisar diferentes fontes de informação, como sinais vitais, áudio e vídeo, para identificar possíveis alterações e gerar alertas.

**A Fase 4 não exige chaves de API nem serviços Azure.** Os componentes são executados localmente, conforme as dependências instaladas.

### Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Pandas:** manipulação e análise dos dados.
- **Scikit-learn:** detecção estatística de anomalias com Isolation Forest.
- **Whisper:** transcrição local de áudio.
- **Transformers:** análise de sentimento opcional.
- **OpenCV:** processamento de vídeo.
- **MediaPipe Pose:** extração opcional de pontos de referência corporais.

### Funcionalidades implementadas

**1. Análise de sinais vitais**

- Leitura de arquivos CSV;
- Verificação de valores fora dos limites definidos;
- Identificação de possíveis anomalias;
- Aplicação do algoritmo Isolation Forest;
- Geração de resultados da análise.

**2. Análise de áudio**

- Transcrição local com Whisper;
- Identificação de termos relacionados a situações de atenção;
- Geração de alertas a partir do conteúdo identificado;
- Análise de sentimento opcional.

**3. Análise de vídeo**

- Processamento de vídeos com OpenCV;
- Extração de informações dos quadros;
- Detecção de pontos corporais com MediaPipe Pose, quando habilitado;
- Geração de informações para análise.

**4. Fusão multimodal**

- Consolidação dos resultados das modalidades;
- Organização dos alertas identificados;
- Geração de um resultado integrado;
- Registro das informações de execução.

A consolidação multimodal utiliza regras de integração dos resultados, não sendo um modelo de fusão multimodal treinado.

### Estrutura dos módulos da Fase 4

```text
src/
└── fase4/
    ├── __init__.py
    ├── anomaly.py
    ├── audio.py
    ├── cli.py
    ├── config.py
    ├── fusion.py
    └── video.py
```

### Configuração e instalação

A configuração detalhada do ambiente, das dependências e das ferramentas open source está documentada em:

[docs/CONFIGURACAO_OPEN_SOURCE_FASE4.md](docs/CONFIGURACAO_OPEN_SOURCE_FASE4.md)

A execução utiliza ferramentas locais, sem necessidade de configuração de serviços Azure.

**Observações:**
- O FFmpeg deve estar instalado e disponível no PATH do sistema.
- O Whisper pode realizar o download dos pesos do modelo na primeira execução.
- O MediaPipe Pose é opcional.
- O Transformers é opcional para análise de sentimento.

### Execução da Fase 4

Para executar somente a análise de sinais vitais:

```bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv
```

Para executar a análise multimodal:

```bash
poetry run python -m src.fase4.cli \
  --vitals data/samples/vitals_demo.csv \
  --audio data/samples/teste_audio.mp4 \
  --video data/samples/teste_video.mp4
```

Opções adicionais:

```bash
--skip-pose
```

Desabilita a análise de pose corporal.

```bash
--sentiment
```

Habilita a análise de sentimento, caso as dependências opcionais estejam instaladas.

### Resultados gerados

Os resultados das execuções são armazenados no diretório:

```text
results/fase4/
├── multimodal_result.json
├── vitals_analysis.csv
└── history/
```

Os arquivos incluem:

- Resultado consolidado da análise multimodal;
- Dados da análise de sinais vitais;
- Histórico das execuções;
- Alertas identificados durante o processamento.

Os resultados são gerados localmente e não precisam ser enviados ao GitHub.

### Testes e validação

O projeto possui testes automatizados utilizando Pytest.

Para executar os testes:

```bash
poetry run python -m pytest -v
```

Validação realizada:

**32 testes aprovados.**

Os resultados detalhados estão disponíveis em:

[docs/RESULTADOS_VALIDACAO.md](docs/RESULTADOS_VALIDACAO.md)

### Relatório técnico

O relatório técnico da Fase 4 apresenta a arquitetura, os módulos implementados, as tecnologias utilizadas, os resultados e as limitações da solução.

[docs/RELATORIO_TECNICO_FASE4.md](docs/RELATORIO_TECNICO_FASE4.md)

## Limitações e Considerações

O projeto possui finalidade acadêmica e experimental.

Os resultados apresentados não representam diagnóstico médico e não devem ser utilizados isoladamente para decisões clínicas ou substituição da avaliação de profissionais de saúde.

A identificação de anomalias e a geração de alertas servem como recursos de apoio à análise e ao monitoramento experimental.

## Como executar o projeto

### Pré-requisitos

- Python compatível com a versão definida no `pyproject.toml`;
- Poetry;
- Git;
- FFmpeg para processamento de áudio e vídeo.

### Instalação

Clone o repositório:

```bash
git clone <URL_DO_REPOSITORIO>
```

Acesse a pasta:

```bash
cd tech-challenge
```

Instale as dependências:

```bash
poetry install
```

Para executar os testes:

```bash
poetry run python -m pytest -v
```

## Autoria

Projeto desenvolvido como parte do Tech Challenge, com foco em inteligência artificial, ciência de dados e tecnologias open source aplicadas ao monitoramento experimental da saúde da mulher.
