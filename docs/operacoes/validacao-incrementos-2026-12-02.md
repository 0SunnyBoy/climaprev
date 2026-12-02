# Validação local dos incrementos — 02/12/2026

> **Registro da avaliação inicial.** Os bloqueios abaixo foram tratados em uma rodada posterior de 02/12. Consulte o [relatório de conclusão](conclusao-qualidade-refatoracao-2026-12-02.md) para o estado final.

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

## Escopo e resultados

| Verificação | Resultado | Limite |
|---|---|---|
| Frontend |73 testes em 12 arquivos passaram; tipagem/build Vite concluídos | Não é teste auditivo real nem benchmark |
| Backend principal |227 testes de domínio/aplicação/schema e rotas passaram | Não é a regressão integral dos módulos científicos |
| API desacoplada |364 testes unitários e de rotas passaram com Redis isolado | Resultado do outro repositório; não somar como testes do principal |
| Python dos módulos novos |Ruff e mypy passaram no escopo verificado | EXE002 ignorado na montagem Windows→Linux; não se alterou a política global |
| Lint frontend |Última execução registrada:0 erros e 52 avisos de estilo | Não declarar lint sem pendências |
| Navegador |Cenário sintético de 7 dias, desktop1280 e celular390, sem rolagem horizontal indevida | Não é uma previsão real nem auditoria completa de acessibilidade |
| Docker local |Frontend HTTP200 e saúde da API ready; grupo climaprev-revisao | Não é hospedagem pública permanente |

As dez falhas observadas na primeira revisão foram tratadas: sete ligadas às mensagens retiradas do resumo e três à falta de matchMedia no ambiente de teste. Novos testes verificam mensagens fora de detalhes recolhidos, ausência de dados, PT/EN, ocorrência de chuva sem inflar risco, limites de faixas, empates, cobertura e GET/POST compacto/expandido.

## Evidência e reprodução

Os logs locais, em uma pasta de trabalho fora do repositório oficial, foram: `weather-frontend-validated.log`, `weather-main-validated.log`, `weather-api-validated.log`, `outlook-frontend-final.log` e capturas `outlook-desktop.png`/`outlook-mobile.png`. Esses nomes registram a origem da afirmação; não são links para arquivos versionados disponíveis no GitHub.

Antes de integrar código, repetir os checks no SHA candidato. Para o frontend: `npm ci --ignore-scripts`, `npm test`, `npm run lint`, `npm run build`. No backend, preparar Redis de teste isolado e executar os diretórios unitários pertinentes e `tests/integration/api`; integrações dependentes de Redis não devem ser interpretadas com REDIS_URL ausente. Rodadas exploratórias sem essa configuração falharam e não são a qualificação final.

O fingerprint do contrato legado da API desacoplada continua sendo verificado após remover apenas os acréscimos aditivos identificados. Isso não altera hashes de protocolos científicos ou arquivos arquivados.

## O que não foi demonstrado

Não houve ganho preditivo comprovado, campanha encerrada, confirmação da candidate-1, calibração de probabilidade, prova de dano/ausência de dano, homologação de produção ou nova validação física da placa. Dependências, performance e distribuição/licença permanecem sujeitas a checks próprios. Nenhum dado experimental reservado foi aberto para escolher parâmetros.

## Revisão integral posterior

Após os checks de escopo acima, a regressão integral passou com 1.242 testes Python, mais 73 do frontend; Ruff global e mypy global também passaram. Isso não libera a integração: o audit npm reportou alto/crítico e dois contratos de aceitação frontend falharam. [Parecer completo, evidências e bloqueios](revisao-qualidade-2026-12-02.md).
