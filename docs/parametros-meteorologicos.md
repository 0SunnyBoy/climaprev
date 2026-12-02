# Parâmetros meteorológicos padronizados — 02/12/2026

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

> **Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.


## Decisão

Não calcular média dos limites de fontes distintas: são finalidades, escalas
temporais e contextos diferentes. Adotar um perfil explícito, versionado,
com unidade e proveniência. weather-outlook-v1 descreve intensidade e extremos;
reference-v1 continua separada para risco histórico, sem alteração silenciosa.
Faixa leve não significa risco local baixo garantido.

## Comparação de referências oficiais

| Fonte / propósito | Fraca | Moderada | Forte | Muito forte |
|---|---|---|---|---|
| OMM, Guia n. 8, 7ª edição (2008), cap.14/anexo | <2,5 mm/h | >=2,5 e <10 | >=10 e <50 | >=50 |
| Alerta Rio, cartilha municipal | até 5 mm/h | >5 até 25 | >25 até 50 | >50 |
| NWS, observação ASOS | até 0,10 pol/h (~2,54 mm/h) | 0,11–0,30 pol/h (~2,79–7,62) | >0,30 pol/h | não separada nessa tabela |
| INMET / guia Defesa Civil, aviso | 20–30 mm/h ou até 50 mm/dia no primeiro patamar de aviso; faixas superiores usam 30–60 e >60 mm/h | Não é classificação genérica de intensidade leve/moderada/forte |

Não chamar uma dessas tabelas de norma única atual mundial. A edição consultada
do guia OMM é histórica. A referência escolhida é documentada e reproduzível,
não uma certificação da previsão. O guia refere-se a intensidade observada em
intervalos curtos; a API só dispõe do maior acumulado em uma hora. Aplicar os
cortes a esse valor é uma aproximação explícita: pode ocultar pancadas breves
mais intensas. A API não converte média horária em intensidade instantânea.

## Perfil de apresentação adotado

### Pico horário previsto de chuva

- null: não classificar; não substituir por zero.
- 0 mm/h: sem acumulado horário previsto, não garantia de tempo seco.
- >0 e <2,5: fraca.
- >=2,5 e <10: moderada.
- >=10 e <50: forte.
- >=50: muito forte (adaptação de nomenclatura da categoria Violent do guia).
- Código de neve: evitar classificar equivalente de precipitação como chuva líquida.

Os cortes 2,5/10/50 estão centralizados em RainIntensityThresholds e a resposta
identifica a referência wmo-guide8. Acumulado diário não é dividido por 24 para
inferir intensidade e não recebe automaticamente a escala horária.

### Ocorrência/probabilidade

0–<30% abaixo da faixa de destaque por probabilidade; 30–<70% possibilidade;
70–100% alta probabilidade. Há sinal de precipitação a partir de 0,1 mm previsto
ou de código de chuva, mesmo sem probabilidade conhecida. Essas faixas30/70 e
o filtro0,1 são decisões de comunicação do ClimaPrev, não critérios oficiais
nem probabilidades calibradas. Não chamar100% de certeza ou chuva contínua.

### Rajada prevista

<40 km/h abaixo da referência de atenção;40–60 atenção;>60–100 elevada;
>100 muito elevada. Adaptação contínua da tabela federal INMET, sem lacunas
entre valores inteiros;100 fica no patamar elevado por decisão conservadora
de continuidade. Não é emissão oficial nem cálculo de probabilidade de dano.
GustAttentionThresholds centraliza40/60/100. Não aplicar Beaufort às rajadas:
Beaufort se refere a vento médio, e o máximo horário do provedor também não é
automaticamente um vento médio de 10 minutos observado.

### Temperatura, umidade e vento máximo

Preservar os números e datas como descritivos. Para calor, precisamos de
climatologia local, anomalia e duração;35 ou40°C não definem sozinhos uma onda
de calor. Umidade média diária não equivale à mínima horária usada para
atenção à baixa umidade. As referências federais20–30%,12–20%,<12% ficam
documentadas para futura entrada horária/mínima, sem aplicá-las à média.

## Resumo de 1 a 7 dias

Pico separado de cada medição, com todos os dias empatados. Máximos para chuva,
rajadas, vento máximo e temperatura máxima; mínimo para temperatura mínima e
menor média diária de umidade. Mostrar valid_days e total_days. Uma máxima
não vira média do período nem ocorre necessariamente no mesmo dia das outras.
Não escolher o dia mais perigoso por média de mm,km/h,°C e%, pois as unidades
e os mecanismos de impacto são incompatíveis. Qualidade/atualidade do resultado
continua valendo para todos os avisos derivados.

## Fontes

- OMM, Guia n. 8 (2008), anexo cap.14, p.I.14-7/PDF323:
  https://www.weather.gov/media/epz/mesonet/CWOP-WMO8.pdf
- Alerta Rio, cartilha municipal:
  https://www.rio.rj.gov.br/dlstatic/10112/6061719/4159505/CARTILHAA2C204.01.11.pdf
- NWS ASOS, intensidade do sensor:
  https://www.weather.gov/asos/PresentWeatherSensor.html
- Governo Federal, critérios de aviso tabela 4/p18:
  https://www.gov.br/mdr/pt-br/centrais-de-conteudo/publicacoes/protecao-e-defesa-civil-sedec/guiapraticodesastres.pdf/@@download/file
- INMET, calor e climatologia:
  https://portal.inmet.gov.br/uploads/notastecnicas/ONDA-DE-CALOR_20082021_VINMET.pdf
- Defesa Civil, baixa umidade:
  https://www.gov.br/mdr/pt-br/assuntos/protecao-e-defesa-civil/baixa_umidade_ar.pdf
- Met Office, Beaufort para vento médio:
  https://weather.metoffice.gov.uk/guides/coast-and-sea/beaufort-scale

## Validação necessária

Essas fontes fundamentam descrição, não demonstram ganho preditivo. Calibrar
impacto exige pares previsão-observação e registros de impacto, separação
temporal de treino/teste e auditoria de ausência/falsos alarmes/eventos perdidos.
Não inventar observações, ajustar histórico nem promover candidate-1.


## Contrato compacto e clientes embarcados

Solicitar `?include_weather_outlook=true` no GET ou POST /api/v1/risk para
receber weather_notices e weather_outlook completos. O site já solicita essa
opção. Sem ela, esses campos são [] e null, preservando uma resposta compacta
para os limites de corpo, nós e memória do firmware existente. A chave de
cache meteorológico não muda: os avisos são derivados ao montar a resposta.
Não foi alterado nem gravado firmware nesta implementação.
