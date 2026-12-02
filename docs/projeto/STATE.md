# STATE — estado atual do ClimaPrev

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

Atualização documental:02/12/2026. [Índice](../README.md) · [Roadmap](ROADMAP.md) · [Pendências](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md)

## Estado por frente

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

| Frente | Situação |
|---|---|
| Base pública de consulta |Janela14/7 e reference-v1 preservadas; sem nova release por documentação |
| Frontend local |Tema por horário, interface progressiva e avisos essenciais reintegrados; 86 testes passaram |
| Avisos locais/API |Chuva provável, intensidade descritiva e picos com datas/cobertura; modo expandido opcional;227 testes no escopo do backend principal |
| Distribuição API |Alterações locais separadas e 364 testes no escopo verificado; sem copiar pesquisa/frontend para seu repositório |
| Embedded |Repositório próprio; não atualizado/gravado nesta rodada; modo compacto preservado para clientes existentes |
| Pesquisa |Candidate-1 sem superioridade confirmada; sem fitting, confirmação ou promoção |
| Piloto |Ledger e conjunto operacional obrigatório ausentes após formatação; progresso/cota não auditáveis |
| Próxima direção |Avisos contextualizados, qualidade explícita e expansão seletiva, com critérios de aceite |

## Entregas e qualificação

[Incremento local](../frontend/incrementos-2026-12-02.md) · [Checks e limites](../operacoes/validacao-incrementos-2026-12-02.md) · [Parâmetros](../parametros-meteorologicos.md).

Qualidade local concluída: **1.246 testes Python e 86 testes frontend passaram**, assim como build, Ruff e mypy. ESLint ficou sem erros/avisos e o audit npm zerou. Gates de navegador, segurança HTTP e fluxo HTTPS desacoplado passaram. Imagens API/frontend sem achados altos/críticos na varredura final. **Bloqueios locais resolvidos; apto a formar PR para a develop, sujeito à CI no SHA candidato.** [Relatório de conclusão](../operacoes/conclusao-qualidade-refatoracao-2026-12-02.md).

## Direção e fronteiras

O resumo deverá priorizar poucos acontecimentos com motivo/data/qualidade, sem virar catálogo permanente de números. Isso é [planejamento](../planejamento/avisos-contextualizados/roadmap.md), não implementação completa. Apenas chuva/rajadas e apresentação descritiva foram ampliadas localmente. UV, baixa umidade horária, indicadores compostos e MLP não estão entregues.

## Pesquisa e integridade

A ausência do ledger original impede audit_quota_progress, deduplicação e conclusão da cota. Não substituir o banco por outro, reconstruir previsões passadas, mover horários ou afirmar conclusão a partir de CSVs. O [registro de bloqueio](../operacoes/piloto-bloqueio-pos-formatacao-2026-11-27.md) permanece aplicável. Recuperação do conjunto original ou campanha complementar com protocolo explícito são etapas distintas.

Nenhuma alteração em partições, hashes científicos, E1/E2/E3, fitting, candidata ou main é autorizada implicitamente por estes documentos. Reference-v1 permanece padrão; descrever intensidade não demonstra ganho de precisão.

## Referências históricas

[Estado até 30/10](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/projeto/STATE-REGISTROS-ATE-2026-10-30.md) · [README de 11/11](README-REGISTRO-2026-11-11.md) · [Relatórios e contexto](../contexto/README.md).
