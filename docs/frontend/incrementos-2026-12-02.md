# Incrementos do frontend e avisos meteorológicos

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

Data: 02/12/2026. [Estado](../projeto/STATE.md) · [Planejamento](../planejamento/avisos-contextualizados/roadmap.md) · [Validação](../operacoes/validacao-incrementos-2026-12-02.md)

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

## Propósito da revisão

Evoluir de uma tela de medições para uma consulta que explique o que merece atenção, quando e por quê. A implementação local já organiza a leitura progressiva; seleção editorial de até três acontecimentos e avaliação de utilidade ainda são planejamento.

## Entregas implementadas localmente

| Área | Comportamento e limite |
|---|---|
| Tema e identidade visual | Céu e paletas para dia, entardecer e noite, em claro/escuro. Período pelo relógio do navegador: 06–17h, 17–19h e 19–06h. Tema persistido em localStorage. Não representa o tempo observado da cidade. |
| Formulário | Superfícies translúcidas, foco visível e seletores de modo/unidade com details/summary. Busca por cidade ou coordenadas e Celsius/Fahrenheit preservadas. |
| Resultado | Resumo inicial e “Ver detalhes do período” recolhido. Medições, fatores de risco, avisos oficiais completos e metodologia ficam nos detalhes. |
| Avisos essenciais | Dados parciais e prioridade oficial permanecem visíveis quando aplicáveis; ressalva da estimativa sempre visível; confirmação de completude fica nos detalhes. Dados antigos continuam identificados. |
| Movimento | Fundo acompanha discretamente a rolagem; alturas e detalhes animados; entrada de cartões. Há suporte a movimento reduzido, sem equivaler a homologação completa de acessibilidade. |
| Ícone meteorológico | Síntese dos códigos do período; variante noturna usa fuso da localidade. Não descreve medição instantânea nem altera o risco. |
| Chuva | Aviso informativo de ocorrência separado de chuva intensa. Probabilidade máxima e acumulado aparecem juntos nos cartões diários. |
| Destaques | Pico horário de precipitação e maior rajada visíveis inclusive nas faixas menores, com datas. Outras medições e fontes ficam recolhidas. |
| Motivos do risco | Nível de atenção e datas vinculadas às condições diárias. Pico de chuva e pico de vento podem ocorrer em dias diferentes. |

## Camadas que não devem ser confundidas

1. **Ocorrência:** possibilidade/alta probabilidade de chuva; não implica grande volume.
2. **Intensidade:** descrição do maior acumulado horário previsto; não é probabilidade de dano.
3. **Risco heurístico:** `forecast_risk` da `reference-v1`, com parâmetros históricos preservados.
4. **Aviso oficial:** `official_alerts`, identificado com fonte e vigência; nunca rebatizado como conclusão própria.
5. **Qualidade:** ausência, cobertura e atualidade; não existe percentual de confiança inventado.

Exemplo de leitura: previsão de 5 mm/dia, probabilidade máxima100%, pico1,3 mm/h e rajada42,1 km/h. O aviso de chuva é relevante mesmo sem chuva intensa. A faixa horária é fraca; a rajada entra na faixa de atenção. Se o pico de vento for em outro dia, sua data deve ser mostrada. Não se declara certeza de chuva contínua nem ausência de risco local.

## Contrato aditivo

GET/POST `/api/v1/risk?include_weather_outlook=true` habilita `weather_notices` e `weather_outlook`. O site local solicita essa opção. Sem a opção, os campos retornam `[]` e `null`, preservando corpo compacto para clientes existentes. APIs antigas sem esses campos continuam aceitas pelo frontend local.

`weather_notices` descreve chuva por dia, valores originais, base e versão `weather-notices-v1`. `weather_outlook` entrega picos por medida, unidade, faixa, todas as datas empatadas e cobertura; versão `weather-outlook-v1`. Não se somam grandezas incompatíveis nem se tira média do risco para ocultar um pico.

[Contrato e critérios](../weather-notices.md) · [Fontes e padronização](../parametros-meteorologicos.md)

## Organização técnica do incremento

- `ClimateBackdrop.vue`: requestAnimationFrame e listener passivo de rolagem.
- `MotionRegion.vue`: ResizeObserver e Web Animations API.
- `RainNotice.vue`: síntese de ocorrência de chuva em PT/EN.
- `WeatherOutlook.vue`: destaques datados e referências.
- `RiskSummary.vue`: mensagens essenciais, detalhes e vínculo de condições com datas.
- `ForecastDayCard.vue`: acumulado/probabilidade e medições progressivas.
- `responseValidation.ts`: validação runtime dos novos campos opcionais.
- Backend: `weather_notices.py`, `weather_outlook.py`, schemas e rotas montam os derivados sem mudar a política de risco nem o cache meteorológico.

Esses caminhos descrevem o incremento local; alguns arquivos ainda não existem na base remota documentada. O conjunto reutiliza Vue 3/TypeScript/Vite, sem nova biblioteca de animação e sem enviar dados adicionais a terceiros.

## Limites e pendências

Não houve avaliação de precisão meteorológica, acessibilidade auditiva real, desempenho em rede móvel ou ensaio prolongado de hardware nesta entrega. Imagens do céu acrescentam cerca de 5,03 MB sem compressão de transporte; duas cópias landscape idênticas ainda merecem revisão. A integração funcional, o audit de dependências e a correção dos avisos de lint são etapas próprias.

O firmware permanece em seu repositório. Sua lógica não foi alterada nem gravada nesta rodada; não se afirma que já exibe os novos avisos. A distribuição da API recebeu alterações locais separadas, sem copiar frontend ou pesquisa para ela.
