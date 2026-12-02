# Avisos informativos de chuva — weather-notices-v1

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

> **Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.


A API acrescenta `weather_notices`, uma lista por dia, separada de `forecast_risk` e de
`official_alerts`. Os campos antigos e reference-v1 permanecem compatíveis. A regra
informativa não eleva automaticamente o risco nem declara que está chovendo agora.

## Critérios iniciais de ocorrência

- Probabilidade máxima prevista no dia >= 70%: `likely` (alta probabilidade).
- Probabilidade >= 30% e < 70%: `possible`.
- Acumulado diário ou máximo horário >= 0,1 mm, ou código meteorológico de chuva:
  também gera `possible` se a probabilidade não atingir 70%, inclusive quando ausente.
- Nenhum sinal: lista vazia, não uma garantia de tempo seco.
- Código de neve exclui o aviso de chuva, pois precipitação pode representar neve.

30/70% são faixas de comunicação iniciais, não limiares calibrados de precisão.
0,1 mm é um filtro de traço previsto, não medição local. A probabilidade máxima
não equivale à duração da chuva nem à probabilidade calibrada do dia inteiro.
Ausências permanecem null; os valores originais e a base do aviso são preservados.
Não multiplicamos probabilidade pelo volume para fabricar outro acumulado.

## Separação de risco

5 mm/dia + 100% gera aviso informativo `likely`, mas não dispara chuva intensa.
O indicador de chuva intensa segue em 20/30 mm horários e 30/50 mm diários
(moderado/alto). Ajustar esses limites exige avaliação observacional e outra
política identificada; não se altera reference-v1 silenciosamente.

## Contrato

Cada aviso contém date, type=rain, likelihood=possible|likely,
probability_max_pct, precipitation_sum_mm, precipitation_max_hourly_mm,
basis (probability/daily_amount/hourly_amount/weather_code), message e
policy_version=weather-notices-v1. O aviso herda a atualidade e a qualidade
do resultado: dados em cache antigos não se tornam previsão nova.

O frontend usa textos PT/EN e mostra um resumo fora dos detalhes recolhidos,
com probabilidade e volume juntos no cartão diário. Clientes antigos podem
ignorar o campo adicional. O firmware não foi atualizado para exibir estes
avisos nesta alteração; não há gravação automática de placa.


## Destaques datados — weather-outlook-v1 (02/12/2026)

`weather_outlook` contém total_days e peaks. Cada pico preserva metric, value,
unit, band, dates (todos os empates), valid_days e reference. Não se faz média
dos dias para decidir o maior destaque: uma média esconderia o pico.
São máximos por medida; temperatura mínima e menor umidade média usam mínimo.
Dados ausentes são omitidos, com cobertura explícita por medida. Ausência de
pico não é garantia de segurança. Valores térmicos preservam a unidade solicitada.

### Fontes oficiais e adaptação

O perfil padrão de intensidade usa os cortes2,5/10/50 mm/h do guia OMM n. 8
(edição 2008), aplicado por aproximação ao maior acumulado horário previsto.
Rajadas usam adaptação contínua40/60/100 km/h do guia federal. Fontes,
comparação com Alerta Rio/NWS, limites e decisões estão em
[parâmetros meteorológicos](parametros-meteorologicos.md).

Temperatura, umidade média, vento máximo e acumulado diário permanecem
descritivos. reference-v1 histórica não muda. Intensidade não equivale a
risco de impacto nem a aviso oficial. Não há conversão de dados em cache
antigos em previsão nova.


## Contrato compacto e clientes embarcados

Solicitar `?include_weather_outlook=true` no GET ou POST /api/v1/risk para
receber weather_notices e weather_outlook completos. O site já solicita essa
opção. Sem ela, esses campos são [] e null, preservando uma resposta compacta
para os limites de corpo, nós e memória do firmware existente. A chave de
cache meteorológico não muda: os avisos são derivados ao montar a resposta.
Não foi alterado nem gravado firmware nesta implementação.
