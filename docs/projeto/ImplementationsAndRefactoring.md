# Catálogo de implementações e responsabilidades

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

## Catálogo de entregas — consolidação de 02/12/2026

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

Os componentes de chuva, destaques datados, animação e validação dos campos opcionais estão descritos no incremento local. A classificação reference-v1 e a infraestrutura científica permanecem separadas da camada descritiva.

[Incremento e comportamento](../frontend/incrementos-2026-12-02.md) · [Planejamento atual](../planejamento/avisos-contextualizados/roadmap.md) · [Estado](../projeto/STATE.md) · [Validação](../operacoes/validacao-incrementos-2026-12-02.md)

## Referência anterior à revisão de dezembro

O texto abaixo preserva a referência anterior. Onde houver versões, contagens ou contratos conflitantes, a consolidação acima e o STATE distinguem o estado local do remoto. Exemplos antigos precisam respeitar a janela14/7 vigente.

> **Revisão contextual — 30/10/2026.** [Estado vigente](STATE.md) · [RDP](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md) · [Refatoração e D+7](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/refatoracao-controle-d7-2026-10-30.md). Versão 0.1.0, janela 14/7, reference-v1 ativa; infraestrutura D+7 separada implementada e desativada. Piloto v5 preservado. Resultados e decisões anteriores neste documento são registros históricos e não qualificam automaticamente novos commits.

Estado de execução/validações em [STATE](STATE.md), pendências em [RDP](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md). Este catálogo descreve caminhos, sem duplicar checkpoints.

| Responsabilidade | Código atual |
|---|---|
| Composição e recursos | `src/climaprev/main.py`, `config.py` |
| Rotas, erros e saúde | `api/routes/`, `api/exception_handlers.py` |
| Entrada/saída HTTP | `api/schemas/risk.py`, `risk_response.py` |
| Caso de uso | `application/services/forecast_query.py` |
| Resolução de local | `application/services/location_resolver.py` |
| Cache/recuperação/lock/heartbeat da previsão | `application/services/forecast_cache.py` |
| Consulta/cache/entrega de avisos | `application/services/alert_query.py` |
| DTOs, conversões e prioridade do resultado | `application/query_result.py` |
| Formato validado do cache | `application/cache_codec.py` |
| Contratos e exceções internas | `application/ports.py`, `application/errors.py` |
| Regras meteorológicas e avaliação | `domain/` |
| HTTP, provedores, Redis e métricas | `infrastructure/`, `api/observability.py` |
| Cliente HTTP frontend | `frontend/src/services/api.ts` |
| Validação JSON em runtime | `frontend/src/services/responseValidation.ts` |
| Prazo/cancelamento compartilhado | `frontend/src/utils/requestDeadline.ts` |
| Interface e estados | `frontend/src/components/`, `frontend/src/composables/` |
| Doubles/builders de testes reutilizados | `tests/support/forecast.py` |
| Experimentos offline e reprodução | `src/climaprev/tools/`, `docs/planejamento/reference-candidate-1/scripts/` |
| Baseline e rodada experimental | `tools/experimental_baseline.py`, `tools/experimental_collection.py` sob `src/climaprev/` |
| Manifesto, orçamento local e execução por slot | `src/climaprev/tools/experimental_campaign.py` |
| Comparação consolidada exploratória de chuva | `src/climaprev/tools/experimental_comparison.py` |
| Arquivo, medições e pareamento exploratório INMET | `src/climaprev/tools/experimental_archive.py`, `experimental_normalization.py`, `experimental_pairing.py` |

A estrutura preserva independência de frontend/backend no monorepo. Extrações não alteram automaticamente identidade de cache, critérios científicos ou publicação. Avisos oficiais e risco heurístico continuam distintos. Scripts de reprodução e arquivos fingerprintados não são conteúdo descartável.

[Execução da refatoração](../operacoes/refatoracao-2026-10-20.md) · [Catálogo histórico](ImplementationsAndRefactoring-HISTORICO-ATE-2026-10-20.md).

## Frente 2 — preparação científica em 28/10/2026

`tools/experimental_equivalence.py` valida contratos declarados de medições e é consultado pelo pareamento de chuva. `tools/experimental_criteria.py` recebe critérios explícitos/evidências e retorna diagnóstico, sem cálculo de intervalos ou promoção. `experimental_comparison.py` explicita controles por estrato. Ver [relatório da rodada](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/frente-2-ordens-1-a-4-2026-10-28.md). Incremento local, 815 testes backend e mypy 85 módulos/Ruff aprovados; ordens científicas 1 a 4 seguem parcialmente dependentes de decisões.

## Preparação reproduzível da Frente 2 — 28/10/2026

`tools/experimental_preparation.py` reconcilia catálogo/versão histórica, prepara calendários desativados e verifica partições/embargos/congelamento antes das emissões de confirmação. `experimental_campaign.py` congela e encaminha inicialização explícita aos modelos compatíveis. `experimental_criteria.py` admite condição de precisão para intervalos de extremos e suporte previsto. Nenhum componente ativa campanha ou demonstra independência sozinho. Ver [relatório de preparação](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/preparacao-frente-2-etapas-1-a-4-2026-10-28.md).

## Continuidade multivariável da Frente 2 — 28/10/2026

`tools/experimental_observations.py` acrescenta temperatura/umidade horárias declaradas e prontidão por janela, sem alterar o importador histórico congelado. `tools/experimental_multivariable.py` pareia janelas exatas por alvo e compara casos comuns contra denominador planejado, com exclusões e sem promoção. Ambos têm identidade congelada no pipeline experimental. 845 testes backend/mypy 88 módulos/Ruff aprovados; ver [relatório](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/continuidade-frente-2-etapas-1-a-4-2026-10-28.md).

## Integração offline e contratos verificados — 28/10/2026

`experimental_evaluation.py` integra arquivos explícitos verificados, CSV e relatórios por horizonte, com escrita exclusiva, identidades de pipeline e sem baseline horária fabricada. `qualify_primary_pilot` em `experimental_preparation.py` verifica prontidão da chuva sem ativar calendários. Correção oficial em `experimental_observations.py`: temperatura média horária; umidade sem agregação instantânea comprovada. 858 testes backend/mypy 89 módulos/Ruff aprovados. [Relatório](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/frente-2-etapas-1-a-5-2026-10-28.md).

## Refatoração e controle D+7 — 30/10/2026

`experimental_d7_control.py` coordena protocolo/calendário/execução; `experimental_d7_archive.py` preserva corpo HTTP original e deriva recorte para o adaptador; `experimental_d7_ledger.py` registra reservas e impede concorrência com o piloto ativo. Handler de validação compartilhado, catálogo numérico do cache e construtor de consulta frontend únicos. [Resultado e segunda revisão](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/refatoracao-controle-d7-2026-10-30.md).
