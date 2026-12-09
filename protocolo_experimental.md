# Protocolo experimental

A avaliação prevê três APIs (OpenAI, Anthropic e Google Gemini), 240 pares gerais distribuídos entre cinco grupos, 20 pares específicos e duas repetições adicionais de 24 pares gerais por API. O total previsto é de 780 execuções principais e 144 adicionais, perfazendo 924 registros planejados. As reservas não equivalem a respostas coletadas.

A avaliação utiliza a rubrica de dez critérios em `rubrica_10_criterios.csv`. O acerto documental completo requer nota 2 nos critérios correção factual, completude e fidelidade/evidência documental. Os campos vazios não representam nota zero. A estabilidade é analisada separadamente. Os identificadores técnicos dos modelos e parâmetros de execução serão registrados conforme a implementação do experimento.

Não há resultados experimentais nesta edição.

## Avaliação e planejamento

A rubrica contém sete critérios ordinais (0–2), dos quais correção factual, completude e fidelidade/evidência são principais, e três marcadores binários (0–1). Os quatro critérios ordinais complementares são precisão, consistência, clareza e profundidade. A segunda codificação de 20% das respostas iniciais prevê 156 avaliações adicionais. No cenário integral, 780 respostas iniciais + 144 repetições = 924 respostas; 924 + 156 = 1.080 avaliações humanas; dez critérios por avaliação = 10.800 decisões (7.800 iniciais, 1.560 da segunda avaliação, 1.440 das repetições). Estimativa de 54 horas a três minutos por avaliação, a testar em piloto, sem treinamento, Gold ou adjudicação.

Os 53 enunciados vigentes (RC6), incluindo 13 revisados, estão no banco e nas planilhas. Antes da coleta, a matriz de aplicabilidade e os referentes das perguntas serão conferidos; o Gold será validado por revisão documental e humana independente. A seleção de 240 pares gerais (48 por grupo) terá adequação verificada prospectivamente por simulação de cenários do modelo misto, com precisão-alvo pré-especificada. Singularidade e não convergência serão tratadas por diagnóstico, ajuste de otimização e simplificação pré-especificada de componentes não identificáveis; se necessário, relatar apenas resultados descritivos. A estabilidade será descrita pela proporção de pares com três classificações de acerto iguais, proporção com três acertos e amplitude das notas ordinais, reportando perdas e denominadores. Os códigos de coleta, consolidação e análise serão desenvolvidos após a qualificação.
