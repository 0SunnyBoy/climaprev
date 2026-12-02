# Revisão de qualidade para integração na develop — 02/12/2026

> **Registro da avaliação inicial.** Os bloqueios abaixo foram tratados em uma rodada posterior de 02/12. Consulte o [relatório de conclusão](conclusao-qualidade-refatoracao-2026-12-02.md) para o estado final.

**Parecer: ainda não integrar o pacote funcional à develop.** A aplicação local passou pelos checks funcionais indicados abaixo, mas há três bloqueios reproduzíveis nos gates de integração. A publicação documental na develop2 não equivale à publicação deste código.

## Versão e escopo avaliados

Cópia local `climaprev-develop-versãoParaRevisão/climaprev-develop/climaprev-develop`, executada no grupo Docker `climaprev-revisao`. A develop consultada permanece em `064444b2fd07bc839364060bd8e99a45ccfc2461`. A documentação foi publicada na develop2 em [ecb7819](https://github.com/0SunnyBoy/climaprev/commit/ecb7819613d6ab019ab459910a92ce97ebe53d02), sobre a base antiga `9fd99b7`, sem sincronização de código entre branches.

O foco foi aplicação principal, frontend e avisos novos. Resultados anteriores da API desacoplada e firmware não são somados a esta regressão. Não houve fitting, abertura de dados experimentais reservados, promoção científica ou gravação de placa.

## Checks executados

| Check | Resultado |
|---|---|
| Regressão Python integral | 1.242 testes passaram em 180,24 s, com warnings tratados como erro |
| Frontend Vitest | 73 testes passaram, em 12 arquivos |
| Frontend build e tipagem | Passaram; Vue/TypeScript e Vite |
| Ruff global `src tests --ignore EXE002` | Passou após corrigir apenas a ordenação de imports de dois testes novos |
| Mypy global `src` | Passou, 104 arquivos |
| ESLint | 0 erros, 52 avisos de estilo; não bloqueia pela configuração atual |
| Audit npm completo | 15 achados: 13 moderados, 1 alto e 1 crítico; reprova o gate `--audit-level=high` |
| Audit npm `--omit=dev` | Nenhuma vulnerabilidade reportada nas dependências de produção; isso não é auditoria da imagem/OS/backend |
| Gate estático de segurança frontend | Falhou na proibição genérica de URLs HTTP/HTTPS no código |
| Gate navegador oficial | Falhou ao esperar `label[for=location-mode]`, ausente na nova estrutura |
| Fluxo visual adicional | Cenário sintético de sete dias, desktop 1280 e mobile 390: aviso de chuva, pico horário, rajada e datas renderizados; sem overflow horizontal |
| Contratos Docker locais | Proxy frontend, hardening de containers e isolamento do perfil de carga passaram |
| Documentação | 29 arquivos do primeiro lote; links relativos resolvidos contra a base develop2 ou referências imutáveis ao commit da develop |

A regressão foi executada contra Redis efêmero em rede interna exclusiva, com hostname `redis`, sem dados do ambiente em uso. A primeira tentativa usou hostname diferente do exigido pelo harness e foi interrompida; não conta como resultado funcional. O mount da cópia ficou somente leitura; cache de teste desabilitado e cache mypy temporário. EXE002 é a mesma exceção utilizada na CI para arquivos montados Windows→Linux.

## Bloqueios para integração funcional

### 1. Dependências de desenvolvimento reprovam o gate de segurança

O lock auditado é o mesmo da cópia local e da imagem de validação (SHA-256 `83f693cec385fb983f5913accf8809d0da28bce33c637af8c28cf70e44498a43`). A auditoria atual reportou:

- **Crítico:** `cross-spawn`, comando em arquivos batch no Windows — [GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m).
- **Alto:** `ws`, exaustão de memória por respostas pong — [GHSA-37g9-w4hg-h9qr](https://github.com/advisories/GHSA-37g9-w4hg-h9qr).
- Treze achados moderados em ferramentas e dependências transitivas.

Esses achados estão no conjunto de desenvolvimento/testes; não demonstram exploração ou inclusão no bundle estático servido por Nginx. Mesmo assim, o workflow atual exige audit sem alto/crítico. Atualizar o lock de forma controlada, verificar compatibilidade e repetir build/testes/audit. Não aplicar correções forçadas de versões maiores sem revisão nem reduzir o nível do gate para obter verde. A origem histórica dessas dependências não foi atribuída ao incremento de avisos.

### 2. Contrato estático de segurança e novas referências estão em conflito

`tests/docker/check_frontend_security.py:35` proíbe qualquer literal `http://` ou `https://` nos componentes. `WeatherOutlook.vue` agora contém links de referência OMM e Defesa Civil, portanto o check falha. A falha não prova vazamento de dados: os links são âncoras abertas por ação do usuário, e não chamadas automáticas da API.

Reconciliar a política: distinguir navegação para referências documentadas de conexões automáticas, manter proibição de código perigoso/segredos e verificar explicitamente os destinos permitidos, protocolos e `rel`. Repetir os checks estático e HTTP completos. Não remover o check inteiro. Como a execução parou no estático, a parte HTTP desse script não foi qualificada nesta rodada.

### 3. Aceitação do navegador ainda descreve a interface anterior

`tests/docker/check_frontend_browser.py:69` exige um `label` ligado ao seletor antigo. A interface atual utiliza `details/summary`, nome acessível por `aria-labelledby` e botões de opção. O script também ainda contém operações `select_option` e expectativas do tema anterior; essas etapas não chegaram a executar nesta tentativa. O novo parâmetro `?include_weather_outlook=true` também precisa ser considerado pelas rotas mockadas do navegador.

Atualizar o teste para o comportamento esperado, sem apagar cobertura: teclado/foco, nome e estado acessíveis, seleção de localidade/unidade, tema/idioma, redução de movimento, nulls, prioridade oficial, dados parciais, conteúdo malicioso inerte e fluxo real API/frontend. Avaliar o controle novo com esses critérios; a falha de seletor não permite concluir sozinha que a aplicação é inacessível nem que está aprovada.

## Qualidade do produto e riscos residuais

A separação entre ocorrência de chuva, intensidade, risco heurístico e alerta oficial foi preservada. Os destaques informam datas e cobertura; empates não são substituídos por médias. Dados ausentes não devem ser zero. `reference-v1` continua padrão. Os limiares de comunicação 30/70% e a adaptação das faixas de rajada não representam probabilidade calibrada de dano ou emissão de aviso oficial. Esses incrementos melhoram comunicação; não comprovam precisão meteorológica maior.

O frontend usa modo expandido opcional; clientes existentes mantêm o modo compacto. Isso não substitui a homologação específica da placa e seus limites de memória/payload. O acervo original do piloto continua bloqueado após formatação e a regressão sintética não restaura capturas perdidas.

Os três fundos de imagem têm aproximadamente 1,61/1,69/1,73 MB cada no build, enquanto o JS principal tem cerca de 136 kB (49 kB gzip). Otimizar imagens e medir carregamento em rede móvel é recomendável; não foi realizado benchmark nem afirmado que todas as imagens são transferidas em cada navegação. Os 52 avisos de estilo também permanecem como manutenção.

Não foram repetidos integralmente nesta rodada: varredura de histórico com Gitleaks, Trivy da imagem/OS, homologação TLS/rotação, fluxo desacoplado HTTPS e leitor de tela com usuários reais. Permanecem checks do candidato final. Não confundir suite pytest completa com todos os workflows de segurança aprovados.

## Sequência para liberar a develop

1. Resolver o audit de dependências e os dois contratos de aceitação, mantendo o nível de proteção e cobertura.
2. Montar o diff funcional sobre a develop correta. Não substituir a develop pela árvore antiga da develop2 nem subir a pasta ZIP inteira indiscriminadamente.
3. Repetir gates completos no SHA candidato, incluindo navegador, segurança, regressão, build e contrato expandido/compacto; anexar resultados ao PR.
4. Integrar somente com checks obrigatórios verdes e documentação alinhada ao código efetivamente publicado.

**Conclusão:** adequada para continuar em revisão, com comportamento funcional verificado no escopo acima; ainda reprovada para integração funcional na develop pelos gates atuais. Documentação e planejamento podem permanecer publicados na develop2.

## Evidência de reprodução

Comandos equivalentes: `pytest -q -W error`; `ruff check src tests --ignore EXE002`; `mypy src`; `npm test`; `npm run build`; `npm run lint`; `npm audit --json`; `npm audit --omit=dev --json`; scripts `check_frontend_security.py`, `check_frontend_browser.py` e contratos Docker citados. Redis exclusivo e credenciais sintéticas são obrigatórios para os testes que os utilizam.

Logs locais da revisão: `quality-pytest-final.log`, `quality-frontend.log`, `quality-build.log`, `quality-ruff-fixed.log`, `quality-mypy.log`, `quality-eslint.log`, `quality-npm-audit.json`, `quality-npm-audit-production.json`, `quality-http-security.log`, `quality-browser-gate.log`, `quality-browser-outlook.log`, `quality-proxy.log`, `quality-hardening.log`, `quality-load-isolation.log`. Esses arquivos e `quality-source-manifest.json` estão na pasta de trabalho externa, não são artefatos distribuídos pelo repositório. O manifesto agrega hashes de 299 arquivos de código/testes/locks, com SHA-256 `eb9dc7214717df453f5751ca9a20a74081b0e1ea224b464fd77072c6e74e22a3`.
