# PROJECT — ClimaPrev

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

## Visão do produto — consolidação de 02/12/2026

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

O propósito passa a priorizar avisos contextualizados e qualidade verificável, com medições sob demanda. O catálogo aumenta apenas quando uma variável melhora uma explicação ou decisão.

[Incremento e comportamento](../frontend/incrementos-2026-12-02.md) · [Planejamento atual](../planejamento/avisos-contextualizados/roadmap.md) · [Estado](../projeto/STATE.md) · [Validação](../operacoes/validacao-incrementos-2026-12-02.md)

## Referência anterior à revisão de dezembro

O texto abaixo preserva a referência anterior. Onde houver versões, contagens ou contratos conflitantes, a consolidação acima e o STATE distinguem o estado local do remoto. Exemplos antigos precisam respeitar a janela14/7 vigente.

> **Revisão contextual — 30/10/2026.** [Estado vigente](STATE.md) · [RDP](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md) · [Refatoração e D+7](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/refatoracao-controle-d7-2026-10-30.md). Versão 0.1.0, janela 14/7, reference-v1 ativa; infraestrutura D+7 separada implementada e desativada. Piloto v5 preservado. Resultados e decisões anteriores neste documento são registros históricos e não qualificam automaticamente novos commits.

Documento de visão e navegação. Estado observado em [STATE](STATE.md), fila no [RDP](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md) e responsabilidades no [catálogo](ImplementationsAndRefactoring.md). Não duplica contagens/execuções; relatórios datados registram checkpoints históricos.

## Visão

O Clima Prev consulta previsões meteorológicas de curto prazo e calcula uma
estimativa de risco para um local e um período de até sete dias consecutivos dentro de uma janela de 14 dias. A resposta
informa a fonte, a qualidade dos dados, a política usada e a disponibilidade
de alertas oficiais. A estimativa não substitui alertas das autoridades.

O sistema reúne uma interface web Vue/TypeScript compilada pelo Vite e servida pelo Nginx, backend
Python/FastAPI, Redis, adaptadores Open-Meteo e integração de avisos ativos do
INMET. Contas de usuário, notificações e personalização continuam fora deste
ciclo.

## Documentação do projeto

[Relatório de implementação de 26/10](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/contexto/RELATORIO-IMPLEMENTACAO-2026-10-26.md): baseline, rodada, manifesto/ledger local, pareamento exploratório e validações. Não representa campanha confirmatória ou implantação.

Continuação científica de 23/10: [direção aprovada](../planejamento/reference-candidate-1/aprovacao-direcao-2026-10-23.md), [fontes e arquivo experimental](../planejamento/reference-candidate-1/fontes-e-coleta-2026-10-23.md) e [parâmetros propostos para revisão](../planejamento/reference-candidate-1/parametros-campanha-propostos-2026-10-23.md).

Estado consolidado: [STATE](STATE.md). Pendências atuais: [RDP 20/10](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md). Cobertura da revisão: [sincronização documental](SINCRONIZACAO-DOCUMENTAL-2026-10-20.md).


| Arquivo                                                          | Conteúdo                                                    |
| ---------------------------------------------------------------- | ----------------------------------------------------------- |
| [Arquitetura](../arquitetura/arquitetura.md)                               | Componentes, camadas, dependências e implantação.           |
| [Fluxos](../arquitetura/fluxos.md)                                         | Consulta, cache, concorrência, falhas e jornada web.     |
| [Fluxos de informação](../arquitetura/fluxos-informacao.md)                | Dados enviados, recebidos, transformados e armazenados.     |
| [Parâmetros de predição](../arquitetura/parametros-de-predicao.md)                   | Entradas, variáveis meteorológicas e limiares do risco.     |
| [Validação e calibração](../arquitetura/validacao-e-calibracao.md)          | Protocolo histórico, pico diário e fallback estatístico.    |
| [Continuação e escopo de previsão](../planejamento/possivel-continuacao-viabilidade-de-aumento-de-escopo-de-previsao.md) | Validação offline, fallback e critérios de ampliação. |
| [Segurança](../seguranca/seguranca.md)                                   | Fronteiras de confiança, controles existentes e lacunas.    |
| [Restrições](../operacoes/restricoes.md)                                 | Regras de entrada, limites operacionais e de interpretação. |
| [Análise dos modelos SIGFAS](../arquitetura/analise-referencias-sigfas.md) | Estrutura aproveitada e diferenças entre projetos.          |
| [Análise documental inicial](../operacoes/validacao-documentacao.md)                      | Evidências, rastreabilidade e limites da verificação.       |
| [ROADMAP](ROADMAP.md)                                            | Escopo de evolução e critérios de conclusão.               |
| [STATE](STATE.md)                                                | Estado observado, decisões e pendências.                    |
| [Operações](../operacoes/operations.md)                                  | Comandos e configuração já documentados.                    |
| [CI](../../.github/workflows/ci.yml)                            | Validação automática no GitHub.                             |

## Como interpretar os documentos

- **Implementado:** comportamento encontrado nos arquivos de código citados.
- **Proposto:** desenho ou requisito para uma próxima implementação.
- **Pendente:** decisão ou verificação ainda necessária.
- **Histórico:** resultado relatado anteriormente, sem nova execução aqui.

Esses estados não representam homologação em produção. O código atual é a
referência para comportamento existente; propostas descrevem mudanças futuras.

## Mapa do workspace

| Local                           | Papel                                                   |
| ------------------------------- | ------------------------------------------------------- |
| `frontend/`                      | Código-fonte Vue/TypeScript, build Vite e apresentação do contrato público. |
| `docker/frontend/nginx.conf`    | Nginx local para servir o frontend e encaminhar API/health. |
| `docker/homolog/entrada/nginx.conf` | Nginx TLS de homologação para servir o frontend e encaminhar API/health. |
| `src/climaprev/api/`            | Contrato HTTP, validação, rate limit e observabilidade. |
| `src/climaprev/application/`    | Orquestração de consulta e portas de integração.        |
| `src/climaprev/domain/`         | Modelos, unidades e política de risco.                  |
| `src/climaprev/infrastructure/` | Clientes HTTP, Redis, Open-Meteo e INMET.             |
| `src/climaprev/api/routes/locations.py` | Busca de localidades e sugestões.                 |
| `src/climaprev/main.py`         | Composição de dependências e ciclo de vida.             |
| `tests/`                        | Testes unitários, integração, contrato, Docker e carga. |
| `docker-compose.yml`            | Execução local e perfil separado de carga.              |

## Escopo da documentação

Este ciclo documenta e implementa a evolução da arquitetura, da integração
e da interface do Clima Prev. A estrutura foi adaptada dos documentos do SIGFAS; não existe
integração de dados entre os dois sistemas identificada neste projeto.

Os diagramas Mermaid são editáveis como texto nos próprios arquivos `.md`.

## Planejamento de implementação

O [contexto da evolução](../planejamento/evolucao-climaprev/context.md)
consolida as premissas do ciclo em execução. A
[spec](../planejamento/evolucao-climaprev/spec.md) contém 23 requisitos,
o [design](../planejamento/evolucao-climaprev/design.md) define os contratos
adotados e as [tasks](../planejamento/evolucao-climaprev/tasks.md)
organizam 25 tarefas em cinco fases. Os incrementos P0–P2.6 estão registrados
no [estado atual](STATE.md) e no [catálogo de implementações](ImplementationsAndRefactoring.md).
Consulte
[STATE](STATE.md) para o checkpoint e as tarefas para o progresso por requisito.
