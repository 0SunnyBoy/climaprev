# Planejamento — avisos contextualizados e qualidade da previsão

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

Data: 02/12/2026. **Situação: planejamento documentado; não uma promessa de implementação concluída.**

[Estado](../../projeto/STATE.md) · [Incrementos locais](../../frontend/incrementos-2026-12-02.md) · [Parâmetros](../../parametros-meteorologicos.md)

## Direção do produto

O ClimaPrev transforma previsões meteorológicas em avisos contextualizados, explicando o que merece atenção e os limites da informação. A prioridade é interpretação útil e qualidade verificável; ampliar o número de variáveis não é objetivo por si só.

Perguntas principais: o que merece atenção, quando, por quê e o que sabemos sobre a qualidade desse resultado? Medições detalhadas continuam acessíveis, sem ocupar todo o primeiro nível da interface.

## Ponto de partida

Já existe localmente: resumo progressivo, avisos essenciais, ocorrência de chuva, intensidade descritiva, picos com datas, fontes e modo compacto. Ainda não existe: seleção automática de até três acontecimentos, duração horária completa, sistema calibrado de confiança, classificação de todos os fenômenos ou comprovação de melhoria preditiva.

## Etapas e aceite

| Etapa | Trabalho | Critério de aceite | Dependência |
|---|---|---|---|
| 0. Integrar a base | Revisar o diff funcional, validar no SHA de destino e registrar versão/proveniência | Código remoto corresponde ao documento; CI e checks próprios conferidos; nenhuma promoção científica implícita | Incremento local |
| 1. Política de avisos | Separar ocorrência, intensidade, atenção, impacto e comunicação oficial; definir nomes e mensagens | Nenhuma frase confunde probabilidade com volume, média com pico ou estimativa com aviso oficial | Etapa 0 |
| 2. Resumo prioritário | Selecionar até três acontecimentos meteorológicos, agrupar redundâncias e preservar datas distintas | Principal compreensível sem abrir medições; avisos oficiais aplicáveis não são escondidos pelo limite de 3 | Etapa 1 |
| 3. Contexto temporal | Incorporar séries horárias, início, fim, persistência e horário do pico | Valores combinados representam o mesmo intervalo; pico isolado não vira condição do dia inteiro | Semântica temporal auditada |
| 4. Qualidade explícita | Atualidade, ausência, cobertura e antecedência; avaliar divergência entre modelos | null não vira zero; confiança numérica só aparece com método/calibração validados | Dados e proveniência |
| 5. Catálogo útil | Consolidar chuva/rajadas; avaliar baixa umidade, desconforto térmico e UV | Cada fenômeno tem dados adequados, referência, regra versionada, testes e texto compreensível | Etapas1–4 |
| 6. Avaliar os avisos | Arquivar previsões contemporâneas e parear observações reais | Métricas por fenômeno/local/antecedência, cobertura e incerteza; comparação fora do conjunto de ajuste | Campanha rastreável |
| 7. Indicadores compostos | Aplicar fórmulas reconhecidas; investigar MLP e alternativas simples depois | Utilidade adicional demonstrada; entradas coincidentes; resultados fora da amostra; adoção explícita | Base observacional suficiente |

Não há prazo artificial fixado. Cada etapa depende do aceite, não apenas de terminar o código. A primeira entrega recomendada é tornar chuva e rajadas úteis no resumo e testar sua compreensão antes de adicionar cartões.

## Seleção proposta dos acontecimentos

1. Avisos oficiais aplicáveis mantêm fonte, vigência e prioridade; ficam em área identificada, fora da supressão editorial.
2. Condições com atenção elevada e dados suficientes precedem condições leves.
3. Duração, proximidade temporal e relevância para o uso orientam o desempate; os critérios devem ser escritos e testados.
4. Agrupar sinais redundantes do mesmo fenômeno. Uma probabilidade alta e 5 mm não devem virar dois alertas de perigo.
5. Uma condição leve aparece quando esclarece a consulta; não se cria um estado de perigo apenas para preencher a tela.
6. Exibir cada máximo com sua data. Em empate, preservar todos os dias ou resumir o intervalo sem sugerir continuidade inexistente.
7. Não calcular média de mm,km/h,°C e%; não tratar média de sete dias como substituta do pior evento.

## Contrato de aviso proposto

Evolução futura, além dos campos atuais: identificador do fenômeno, regra/versão, nível, início/fim, pico, valores e unidades, motivo, fonte/referência, qualidade, atualidade e limitações. Evento oficial terá origem e vigência próprias. Mudanças são aditivas/versionadas; clientes embarcados recebem resumo compacto e limites de tamanho/nós/memória precisam de testes específicos.

## Critério para incluir um fenômeno

- Utilidade: qual dúvida ou decisão esclarece?
- Dados: variável, unidade, intervalo, cobertura geográfica e antecedência disponíveis?
- Fundamento: fórmula/critério aplicável ou hipótese claramente experimental?
- Comunicação: texto entende-se sem transformar incerteza em certeza?
- Validação: observação/impacto de referência, denominador, ausência e método de avaliação definidos?
- Operação: custo de chamadas, orçamento, cache, timeout e fallback conhecidos?
- Acessibilidade: teclado, leitor de tela, cores e movimento reduzido verificados?

Sem resposta suficiente, o fenômeno não entra como aviso operacional. Médias diárias não substituem mínimos horários nem combinam extremos de horários diferentes.

## Catálogo e viabilidade

| Prioridade | Fenômeno | Dados e cuidado |
|---|---|---|
| Inicial | Chuva e rajadas | Valores atuais disponíveis; distinguir ocorrência, intensidade e atenção; localmente implementados |
| Próxima avaliação | Baixa umidade | Coletar mínima/horária, não aplicar limites instantâneos à média diária |
| Próxima avaliação | Desconforto térmico | Temperatura aparente ou fórmula reconhecida com entradas do mesmo horário; não diagnosticar saúde individual |
| Próxima avaliação | UV | Variável prevista e referência reconhecida; exibir quando relevante, sem cartão permanente obrigatório |
| Posterior | Baixa visibilidade/nevoeiro/geada | Resolução/modelo/localidade e efeitos locais; não inferir só pela umidade |
| Experimental | Tempestade/incêndio | Instabilidade/vento/antecedentes; não confirmar raios, granizo ou incêndio por um índice isolado |
| Fora da entrega atual | Alagamento urbano/deslizamento | Exigem dados de drenagem, relevo, solo, vulnerabilidade e observações/impactos |

Open-Meteo pode continuar fornecedor central de previsão, sujeito à disponibilidade de cada variável/modelo/horizonte. Qualidade do ar e vazão de rios usam APIs/produtos separados no mesmo serviço, com cobertura própria. Avisos oficiais brasileiros continuam na integração INMET. Uma fonte central simplifica integração, mas também concentra indisponibilidade/cota. Não há nova contratação ou troca de provedor autorizada por este documento.

## Medir qualidade sem fabricar confiança

| Dimensão | Como avaliar |
|---|---|
| Compreensão | Usuário identifica fenômeno, dia, motivo e limite sem abrir todas as medições; registrar erros de interpretação |
| Usabilidade | Conclusão de tarefas, tempo, abandono, compreensão de dados parciais e distinção de aviso oficial |
| Evento categórico | Acertos, falsos alarmes, eventos perdidos, precision/recall e matriz de confusão, com alvo e janela definidos |
| Valor contínuo | MAE/viés por variável e antecedência, respeitando unidade e agregação |
| Probabilidade | Brier score e calibração apenas com amostra e eventos adequados; sem rótulo de confiança arbitrário |
| Cobertura | Pares válidos/esperados, ausências, antecedência e atualidade; denominador zero produz null |
| Operação | Latência, erro, fallback, cota do provedor e tamanho da resposta |

Separar ajuste de avaliação temporal. Não escolher limiares pelo resultado dos dados reservados. O piloto com arquivos perdidos não pode ser reconstruído por contagem de CSVs nem por previsões retroativas. Reconciliar o acervo ou aprovar campanha complementar distinta antes de conclusões científicas.

## Fronteiras entre repositórios

- ClimaPrev: experiência web, backend do produto e pesquisa documentada.
- ClimaPrev-API: distribuição funcional do serviço; recebe contrato e regras aprovadas, sem copiar frontend/pesquisa.
- ClimaPrev-Embedded: firmware por placa, avisos prioritários compactos e testes de recursos. Nada de firmware é movido para o repositório principal.

Sensores, rádio LoRa ativo, rede neural treinada, notificações, contas e infraestrutura de produção não são declarados concluídos. MLP só será considerada com alvo, base, baselines, partições e avaliação definidos.

## Referências de disponibilidade

- [Open-Meteo Forecast](https://open-meteo.com/en/docs): variáveis e semântica; conferir suporte por modelo e localidade.
- [Open-Meteo Air Quality](https://open-meteo.com/en/docs/air-quality-api): produto separado, cobertura e horizonte próprios.
- [Open-Meteo Flood](https://open-meteo.com/en/docs/flood-api): vazão simulada e limitações de resolução; não é mapa de alagamento urbano.

