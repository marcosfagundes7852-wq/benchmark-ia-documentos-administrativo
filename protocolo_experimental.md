# Protocolo experimental

A avaliação prevê três APIs (OpenAI, Anthropic e Google Gemini), 240 pares gerais distribuídos entre cinco grupos, 20 pares específicos e duas repetições adicionais de 24 pares gerais por API. O total previsto é de 780 execuções principais e 144 adicionais, perfazendo 924 registros planejados. As reservas não equivalem a respostas coletadas.

A avaliação utiliza a rubrica de dez critérios em `rubrica_10_criterios.csv`. O acerto documental completo requer nota 2 nos critérios correção factual, completude e fidelidade/evidência documental. Os campos vazios não representam nota zero. A estabilidade é analisada separadamente. Os identificadores técnicos dos modelos e parâmetros de execução serão registrados conforme a implementação do experimento.

Não há resultados experimentais nesta edição.

## Consolidação descritiva

O script `consolidar_avaliacao.py` utiliza somente a biblioteca padrão do Python. As abas das três APIs devem ser exportadas em CSV, com seus nomes originais. O script calcula médias dos critérios ordinais, proporções dos marcadores binários e proporção de acertos documentais completos por API e tipo de execução; não substitui os procedimentos de análise de estabilidade, concordância ou inferência estatística.
