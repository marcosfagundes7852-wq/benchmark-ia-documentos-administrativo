# Protocolo experimental

O experimento prevê a avaliação de três APIs de inteligência artificial generativa (OpenAI, Anthropic e Google Gemini), utilizando 240 pares gerais distribuídos entre cinco grupos documentais e 20 pares específicos. Para a análise de estabilidade, serão realizadas duas execuções adicionais de 24 pares gerais por API.

O planejamento contempla 780 execuções principais e 144 adicionais, totalizando 924 respostas previstas. Esses quantitativos correspondem ao dimensionamento experimental, não a resultados já coletados.

A avaliação será realizada mediante a rubrica de dez critérios, disponível no arquivo `rubrica_10_criterios.csv`. O acerto documental completo corresponde à obtenção da pontuação máxima (2) nos critérios de correção factual, completude e fidelidade à evidência documental. Os campos não preenchidos não representam pontuação zero.

Os identificadores técnicos dos modelos, os parâmetros e as condições de execução serão registrados durante a implementação experimental.

## Avaliação e dimensionamento

A rubrica compreende sete critérios ordinais (0–2) e três indicadores binários (0–1). Os critérios ordinais são classificados em:

- **Principais:** correção factual, completude e fidelidade à evidência documental.
- **Complementares:** precisão, consistência interna, clareza e profundidade.

Os indicadores binários identificam a ocorrência de erros, omissões e alucinações.

A avaliação independente de 20% das respostas iniciais prevê 156 avaliações adicionais. O dimensionamento total compreende:

| Etapa                                             | Quantidade |
| ------------------------------------------------- | ---------- |
| Respostas iniciais                                | 780        |
| Respostas adicionais para análise de estabilidade | 144        |
| Total de respostas                                | 924        |
| Avaliações independentes adicionais               | 156        |
| Total de avaliações humanas                       | 1.080      |
| Total de decisões por critério                    | 10.800     |

Considerando uma duração média de três minutos por avaliação, estima-se uma carga de trabalho de 54 horas, sujeita à confirmação em teste piloto, sem contabilizar o treinamento dos avaliadores, a validação do Gold e a resolução de divergências.

## Preparação e validação experimental

O banco de 53 perguntas está integrado à matriz de aplicabilidade e às planilhas de avaliação. Antes da coleta experimental, serão concluídas a classificação da aplicabilidade, a seleção das unidades experimentais e a validação documental e humana independente das respostas de referência (Gold).

A adequação da amostra de 240 pares gerais, distribuídos igualmente entre os cinco grupos documentais, será verificada mediante simulações de cenários do modelo estatístico de efeitos mistos, considerando critérios de precisão previamente estabelecidos.

Eventuais problemas de convergência ou singularidade serão tratados mediante diagnóstico, ajustes de otimização e simplificação previamente definida dos componentes do modelo. Caso não seja possível obter estimativas confiáveis, os resultados serão apresentados de forma descritiva.

## Análise de estabilidade

A estabilidade das respostas será avaliada separadamente, considerando a proporção de pares com classificações de acerto idênticas nas três execuções, a proporção de pares com acerto documental completo nas três execuções e a amplitude das pontuações ordinais.

Serão registrados os denominadores utilizados e eventuais perdas experimentais.

Os códigos de coleta, consolidação e análise dos dados serão desenvolvidos após a qualificação, conforme os procedimentos metodológicos estabelecidos neste protocolo.

Reconciliar a contagem das avaliaçõesExplicitar o desenho das 780 execuções
