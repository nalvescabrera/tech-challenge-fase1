# Tech Challenge --- Fase 4

## Sistema Inteligente de Suporte ao Diagnóstico --- Saúde da Mulher

### 1. Objetivo

Estender o projeto das fases anteriores, que contém análise de dados de
câncer de mama (bases SEER e Wisconsin), modelos de classificação e
explicabilidade, com um protótipo acadêmico de processamento multimodal.
A extensão recebe dados de sinais vitais, áudio e vídeo e consolida
achados em alertas para revisão humana.

### 2. Arquitetura e fluxo

1.  **Entrada:** recebimento opcional de CSV de sinais vitais, áudio e
    vídeo.
2.  **Áudio:** Whisper realiza transcrição local em português. O texto é
    pesquisado por termos configurados como críticos. Um classificador
    de sentimento com Transformers pode ser habilitado opcionalmente.
3.  **Vídeo:** OpenCV mede variações entre quadros. MediaPipe Pose,
    quando instalado e compatível, tenta localizar landmarks corporais
    em cada quadro.
4.  **Sinais vitais:** validação de dados, regras didáticas e Isolation
    Forest para identificar observações atípicas.
5.  **Fusão:** os achados de cada modalidade são reunidos em alertas com
    identificação da origem.
6.  **Saída:** relatório JSON e CSV em `results/fase4/`.
7.  **Histórico:** cada execução gera um arquivo JSON individual no
    diretório `results/fase4/history/`, permitindo consultar resultados
    anteriores. Cada execução possui um identificador próprio,
    permitindo rastrear os resultados e consultar o histórico de
    processamento.
8.  **Tratamento de erros:** falhas em uma modalidade são registradas
    sem interromper necessariamente o processamento das demais.

### 3. Tecnologias

  -----------------------------------------------------------------------
  Modalidade              Tecnologia              Função
  ----------------------- ----------------------- -----------------------
  Áudio                   Whisper                 Transcrição de fala
                                                  para texto

  Texto                   Transformers (opcional) Classificação textual
                                                  genérica de sentimento

  Vídeo                   OpenCV                  Leitura de vídeo e
                                                  estatísticas de
                                                  movimento entre quadros

  Vídeo                   MediaPipe Pose          Detecção experimental
                                                  de landmarks corporais

  Sinais vitais           Scikit-learn /          Identificação não
                          Isolation Forest        supervisionada de
                                                  padrões atípicos

  Integração              Python / Pandas         Consolidação e
                                                  exportação de
                                                  resultados
  -----------------------------------------------------------------------

### 4. Demonstração de anomalias

O arquivo `data/samples/vitals_demo.csv` contém dados inteiramente
sintéticos. A linha `2026-01-01T08:20:00` contém frequência cardíaca
132, pressão sistólica 178, SpO2 88 e temperatura 38,7. O protótipo
sinaliza essa linha pelos limites didáticos definidos em
`src/fase4/anomaly.py`, além de executar Isolation Forest.

Os limites são exclusivamente demonstrativos, não representam protocolos
médicos, intervalos de referência universais ou recomendações clínicas.
O resultado do Isolation Forest depende da distribuição dos dados
fornecidos.

### 5. Execução

Consulte `docs/CONFIGURACAO_OPEN_SOURCE_FASE4.md` para instalação
modular, comandos e requisitos.

**Execução somente com sinais vitais:**

``` bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv
```

**Execução integrada das três modalidades:**

``` bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv --audio data/samples/teste_audio.mp4 --video data/samples/teste_video.mp4
```

Os resultados são gravados em `results/fase4/multimodal_result.json` e,
quando a modalidade de sinais vitais é processada com sucesso, em
`results/fase4/vitals_analysis.csv`. O histórico individual é armazenado
em `results/fase4/history/`.

### 6. Resultados e evidências

A validação da Fase 4 foi realizada utilizando os arquivos de
demonstração disponíveis no projeto, incluindo dados de sinais vitais,
áudio e vídeo.

Os principais resultados obtidos foram:

**Sinais vitais**

-   Processamento de 10 registros do arquivo `vitals_demo.csv`.
-   Identificação de uma observação atípica em `2026-01-01T08:20:00`.
-   A observação apresentou frequência cardíaca de 132 bpm, pressão
    sistólica de 178 mmHg, SpO2 de 88% e temperatura de 38,7 °C.
-   As regras demonstrativas sinalizaram os quatro indicadores, e o
    Isolation Forest também classificou a observação como atípica.

**Áudio**

-   Processamento do arquivo de áudio de demonstração utilizando Whisper
    local.
-   Identificação do termo crítico "falta de ar" na transcrição.
-   Geração de alerta com severidade `revisao_prioritaria`.

**Vídeo**

-   Processamento do arquivo de vídeo utilizando OpenCV.
-   Execução da análise experimental de pose com MediaPipe.
-   Identificação de 33 landmarks corporais em média nos quadros
    processados.
-   Nenhum evento de vídeo foi classificado como alerta nessa execução.

**Fusão multimodal**

-   Consolidação dos alertas de sinais vitais e áudio.
-   Identificação da origem de cada alerta.
-   Priorização dos achados que exigem revisão humana.
-   Tratamento independente de erros, permitindo que as demais
    modalidades continuem sendo processadas quando uma delas falha.

O sistema também gerou arquivos individuais de histórico em
`results/fase4/history/`, além do arquivo consolidado
`multimodal_result.json`.

**Testes automatizados**

A suíte de testes foi executada com sucesso:

``` text
32 passed in 7.03s
```

Os testes abrangem os módulos do projeto, incluindo detecção de
anomalias, fusão multimodal, processamento de dados, otimização,
monitoramento e comportamento da CLI diante de falhas.

Os resultados são experimentais e demonstrativos. Não foram utilizados
dados clínicos reais nem realizadas avaliações com pacientes. Portanto,
este relatório não afirma métricas clínicas de acurácia, sensibilidade,
especificidade ou desempenho diagnóstico.

A transcrição de áudio e a análise de vídeo dependem das respectivas
bibliotecas e modelos instalados. O primeiro uso do Whisper e de modelos
Transformers pode exigir o download de pesos pela internet; depois, a
inferência ocorre localmente.

### 7. Limitações e segurança

-   O sistema é um protótipo acadêmico, não um dispositivo médico.
-   Termos críticos são busca lexical simples; não interpretam contexto,
    negação, gravidade ou urgência.
-   Classificação de sentimento não representa estado clínico nem
    diagnóstico.
-   Transcrição não detecta, por si só, fadiga ou disartria. Isso
    exigiria características acústicas específicas, dados rotulados e
    validação independente.
-   Movimento entre quadros não identifica anomalia clínica. MediaPipe
    Pose fornece landmarks, não avaliação clínica automática de postura
    ou técnica.
-   Isolation Forest é não supervisionado e pode produzir falsos
    positivos/negativos; as regras são didáticas.
-   Todo alerta deve ser revisado por profissional habilitado. Não usar
    o sistema para decisões assistenciais.
-   Utilizar dados anonimizados/sintéticos, controle de acesso e boas
    práticas compatíveis com a LGPD.

### 8. Relação com fases anteriores

A implementação preserva os arquivos, modelos e notebooks existentes
relacionados às bases SEER e Wisconsin. A Fase 4 acrescenta módulos em
`src/fase4/` e não altera os resultados históricos dos modelos
anteriores.

### 9. Licenças e uso

As bibliotecas utilizadas têm licenças open source próprias (por
exemplo, MIT, BSD, Apache 2.0); confira as licenças dos pacotes e dos
pesos de modelos escolhidos antes de redistribuir. O modelo Whisper
requer download inicial de pesos. O checkpoint de sentimento configurado
pode ter termos próprios de uso no Hugging Face; verifique o cartão do
modelo antes de uso externo.

------------------------------------------------------------------------

**Aviso:** resultados sintéticos e experimentais para fins educacionais.
Não utilizar para diagnóstico, triagem ou monitoramento clínico real.
