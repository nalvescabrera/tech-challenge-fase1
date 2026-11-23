# Registro de validação técnica do pacote

## 1. Ambiente e testes automatizados

A suíte de testes automatizados foi executada no ambiente local de
desenvolvimento com o comando:

``` bash
poetry run python -m pytest -v
```

**Resultado da última execução registrada:**

``` text
32 passed in 7.03s
```

A suíte inclui testes dos módulos do projeto, abrangendo detecção de
anomalias, fusão multimodal, processamento de dados, otimização,
monitoramento e comportamento da CLI diante de falhas.

## 2. Validação de sinais vitais

Foi executado o comando:

``` bash
poetry run python -m src.fase4.cli --vitals data/samples/vitals_demo.csv
```

A execução processou 10 registros do arquivo sintético
`data/samples/vitals_demo.csv` e gerou:

-   `results/fase4/multimodal_result.json`
-   `results/fase4/vitals_analysis.csv`

O registro de `2026-01-01T08:20:00` foi sinalizado como atípico. Ele
contém frequência cardíaca de 132 bpm, pressão sistólica de 178 mmHg,
SpO2 de 88% e temperatura de 38,7 °C. Os quatro indicadores
ultrapassaram os limites demonstrativos definidos no código, e o
Isolation Forest também classificou a observação como atípica.

## 3. Validação de áudio

Foi executada a análise do arquivo de áudio de demonstração
`data/samples/teste_audio.mp4` por meio da CLI integrada.

O processamento local com Whisper identificou o termo crítico **"falta
de ar"** na transcrição. O sistema gerou um alerta com severidade
`revisao_prioritaria`.

## 4. Validação de vídeo

Foi executada a análise do arquivo de vídeo de demonstração
`data/samples/teste_video.mp4`.

O processamento utilizou OpenCV e MediaPipe Pose. Na execução com
análise de pose habilitada, foram identificados, em média, 33 landmarks
corporais nos quadros processados. Nenhum evento de vídeo foi
classificado como alerta nessa execução.

## 5. Validação integrada e tratamento de falhas

Também foi executada a CLI com as três entradas --- sinais vitais, áudio
e vídeo --- em uma mesma execução.

O sistema consolidou os alertas de sinais vitais e áudio, identificando
a origem de cada achado. Não foram gerados alertas de vídeo nessa
amostra.

Foi realizado ainda um teste com um caminho inexistente para o arquivo
CSV de sinais vitais e uma entrada de áudio válida. O erro de leitura
dos sinais vitais foi registrado em `errors`, enquanto o processamento
de áudio continuou e o resultado e o histórico foram salvos.

Cada execução gera um arquivo JSON individual no diretório
`results/fase4/history/`, além do resultado consolidado em
`results/fase4/multimodal_result.json`.

## 6. Escopo e limitações da validação

Esta validação registra testes automatizados e execuções com arquivos de
demonstração sintéticos ou preparados para teste. As execuções de áudio
e vídeo confirmam o funcionamento técnico dos módulos no ambiente
utilizado, mas não constituem validação clínica.

Não foram utilizados dados clínicos reais nem realizadas avaliações com
pacientes. Portanto, os resultados não demonstram acurácia,
sensibilidade, especificidade ou desempenho diagnóstico.

Os limites aplicados aos sinais vitais são didáticos. A identificação de
termos no áudio é lexical e não interpreta, por si só, contexto,
negação, gravidade ou urgência. A análise de movimento e os landmarks de
pose não representam avaliação clínica.

O sistema é um protótipo acadêmico. Seus alertas devem ser tratados
apenas como resultados experimentais para revisão, não devendo ser
utilizados para diagnóstico, triagem ou decisões assistenciais.
