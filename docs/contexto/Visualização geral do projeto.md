# Visão geral do ClimaPrev

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

## Visão geral — consolidação de 02/12/2026

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

A aplicação principal mantém web/backend/pesquisa; a API e o Embedded têm repositórios próprios. A direção atual é interpretar dados em avisos úteis e explicar limites, sem declarar melhoria preditiva por mudança visual.

[Incremento e comportamento](../frontend/incrementos-2026-12-02.md) · [Planejamento atual](../planejamento/avisos-contextualizados/roadmap.md) · [Estado](../projeto/STATE.md) · [Validação](../operacoes/validacao-incrementos-2026-12-02.md)

## Referência anterior à revisão de dezembro

O texto abaixo preserva a referência anterior. Onde houver versões, contagens ou contratos conflitantes, a consolidação acima e o STATE distinguem o estado local do remoto. Exemplos antigos precisam respeitar a janela14/7 vigente.

O ClimaPrev consulta previsões de curto prazo e calcula estimativas heurísticas de risco, apresentando fonte, qualidade dos dados e avisos oficiais separadamente. Reference-v1 permanece em uso; os experimentos da candidata não representam uma previsão superior já aprovada.

Frontend Vue/TypeScript e API FastAPI possuem builds e Composes independentes no mesmo repositório. Redis suporta cache, locks, limites e métricas temporárias; não armazena um histórico público de consultas. O caso de uso coordena serviços distintos de local, previsão e avisos, com regras meteorológicas no domínio e integrações na infraestrutura.

A janela pública tem 14 datas elegíveis, hoje UTC até +13, com consultas de um a sete dias consecutivos. Existe recuperação de falhas/cancelamento e inspeção responsiva local; leitor de tela permanece pendente. O horizonte 14/7 está implementado e qualificado na develop em ffa50f1.

O produto pretende ter código aberto e permitir serviços empresariais e apoio da comunidade. Coleta e comparação experimental de modelos/fontes estão implementadas; ganho de precisão da candidata e enquadramento das licenças continuam pendentes. Hospedagem adiada.

[Estado e validações](../projeto/STATE.md) · [Pendências](RELATORIO-PENDENCIAS-2026-10-20.md) · [Arquitetura](../arquitetura/arquitetura.md) · [Histórico](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/contexto/VISAO-GERAL-HISTORICO-ATE-2026-10-20.md).
