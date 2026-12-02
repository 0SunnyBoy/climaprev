# Conclusão — controle de qualidade e refatoração do ClimaPrev

> **Publicação posterior autorizada:** em 02/12/2026, o usuário solicitou subir a versão local na develop. Esta entrega incorpora o pacote funcional sobre a base 064444b2; o parecer abaixo registra a qualificação local anterior. A CI do SHA publicado permanece a evidência remota de integração.

Data: **02/12/2026**, America/Sao_Paulo.

**Parecer: os bloqueios locais identificados foram resolvidos. A cópia revisada está apta a formar um PR para a develop, condicionado à CI no commit de integração.** Este relatório não declara deploy, merge, publicação de firmware ou precisão meteorológica superior.

## Entrega realizada

O trabalho foi executado em uma cópia de validação isolada e consolidado na pasta local de revisão, preservando alterações concorrentes por conferência de hashes. O foco é a aplicação principal: frontend, backend que fornece seus avisos, Docker e contratos de aceitação. A API desacoplada e o firmware permanecem repositórios distintos; não foram atualizados ou gravados nesta rodada.

A atualização de documentação publicada anteriormente na develop2 não corresponde à publicação do pacote funcional. O próximo passo é preparar o diff sobre a develop atual e executar os workflows no SHA candidato, sem substituir a base pelo conteúdo antigo da develop2.

## Pendências resolvidas

| Situação anterior | Resultado após correção |
|---|---|
| Audit npm: 13 moderadas, 1 alta e 1 crítica | **Zero vulnerabilidades reportadas**, incluindo dependências de desenvolvimento |
| ESLint: 52 avisos | **Zero erros e zero avisos**, inclusive com `--max-warnings 0`; CI ajustada para manter esse limite |
| Gate estático rejeitava qualquer URL | Catálogo explícito de duas referências HTTPS; endpoints externos nos componentes continuam proibidos; testes negativos adicionados |
| Navegador esperava seletores antigos | Testes migrados para os controles reais, com nome acessível, teclado, foco, Escape e estado de seleção |
| Mocks e testes desacoplados não consideravam a query opcional | Matching por rota atualizado para aceitar `include_weather_outlook=true` sem enviar dados da consulta na URL |
| Animação de rolagem duplicada e sem limpeza uniforme | Uma implementação cancelável, com limpeza ao desmontar e respeito à intervenção do usuário/redução de movimento |
| Evidência de execução sobrescrevia um arquivo histórico datado | Novos resultados em `artifacts/decoupling-browser.json`, ignorado pelo Git e coletado pela CI; histórico preservado |
| Imagem API: 7 ocorrências altas em pacotes Alpine | Pacotes corrigidos; **zero achados HIGH/CRITICAL** na imagem final analisada |
| Imagem frontend antiga: 77 ocorrências altas e 3 críticas | Nginx stable fixado por digest e Alpine atualizado; **zero achados HIGH/CRITICAL** na imagem final analisada |

Os números de Trivy são ocorrências por pacote/vulnerabilidade e não uma contagem de ataques ou CVEs distintos. A análise não demonstrou exploração. A atualização corrigiu a base de distribuição em uso nos artefatos avaliados.

## Refatoração do código novo

- `usePanelScroll.ts` concentra animação, cancelamento por roda/toque, substituição de animação e limpeza no unmount. É compartilhado pelo resultado e pelo resumo de risco.
- `WeatherConditionIcon.vue` concentra o SVG e a seleção do ícone. Os grupos de códigos evitam listas repetidas e mantêm a precedência meteorológica anterior.
- `RiskSummary.vue` passou de **192 para 123 linhas**, separando apresentação do ícone e comportamento de rolagem. Datas das condições são calculadas uma vez por atualização reativa, em vez de refiltrar duas vezes no template.
- `ForecastResult.vue` passou de **84 para 76 linhas**, reutilizando a mesma rolagem e limpando seus callbacks ao desmontar.
- `weather_codes.py` compartilha os grupos WMO de chuva/neve entre os dois módulos informativos; a seleção de picos lê cada medição uma vez.
- `weatherReferences.ts` centraliza referências de navegação. O check de segurança aceita somente os destinos conhecidos nesse catálogo e mantém as demais proteções contra execução/injeção.
- O fixture de TLS desacoplado reutiliza a imagem frontend corrigida, removendo uma segunda base Nginx desatualizada.

Reduzir o tamanho de componentes não significa apagar funcionalidades. Foram mantidos modo compacto/expandido, unidades, datas empatadas, cobertura, nulls, prioridade dos avisos oficiais, mensagens essenciais e interface progressiva. O aumento de testes e a extração de responsabilidades são intencionais; não se afirma uma redução artificial do total de linhas do projeto.

## Dependências e manutenção

O lock foi atualizado de maneira controlada, sem `npm audit fix --force`. `vue-tsc` foi migrado para 3.3.14 e as versões compatíveis do restante da cadeia foram resolvidas no lock. Como `js-beautify` ainda declarava dependências transitivas vulneráveis, há overrides restritos a **editorconfig 4.0.2** e **glob 15.0.0** dentro dessa ferramenta. Não há override global indiscriminado de minimatch.

O frontend requer **Node.js 22 ou superior**. A compatibilidade dos overrides foi verificada com build, tipagem, testes Vue e smoke de formatação HTML. Revisar/remover os overrides quando o upstream incorporar as correções e o audit continuar zerado. A versão do compilador de firmware não foi alterada.

O Docker da API impõe os mínimos corrigidos de BusyBox/OpenSSL, além de atualizar o Alpine. O Nginx do frontend usa `stable-alpine` fixado pelo digest `8eb04fe3b385090e9aa02961f77398ad09b6bf33ab07f6669a5bb7acce22c0d3`; não é uma tag flutuante sem pin.

## Validação final

| Verificação | Resultado |
|---|---|
| Pytest integral, warnings como erro, Redis exclusivo | **1.246 testes passaram**; execução final: 166,68 s (2 min 46 s) |
| Frontend Vitest | **86 testes em 14 arquivos passaram** |
| Build Vue/TypeScript/Vite com instalação pelo lock | **Passou** |
| ESLint estrito | **Zero erros/avisos** |
| Ruff global de src/tests | **Passou**; EXE002 é a exceção Windows→Linux já utilizada pela CI |
| Mypy global | **Passou**, 105 arquivos |
| Audit npm | **Zero achados** no conjunto auditado |
| Segurança estática e HTTP | **Passou** |
| Navegador same-origin | **Passou**: controles acessíveis, idioma/tema, unidades, nulls, prioridade oficial e conteúdo malicioso inerte |
| Navegador HTTPS frontend/API separados | **10 verificações passaram**, com provedor meteorológico sintético e FastAPI/Redis reais |
| Segurança de containers locais | Proxy, hardening e isolamento de carga **passaram** |
| Isolamento runtime | UID 10001; pacote presente; testes, docs, env e ferramentas de desenvolvimento ausentes |
| Gitleaks dos arquivos de distribuição | **Nenhum segredo encontrado**; não é análise do histórico Git completo |
| Trivy API e frontend finais | **Zero HIGH/CRITICAL**; não se afirma ausência de achados em severidades que não foram solicitadas ao scanner |

Os 13 testes adicionais do frontend cobrem precedência/fallback do ícone e cancelamento/limpeza/redução de movimento na rolagem. Quatro testes Python adicionais verificam rejeição de destinos externos e chamadas indevidas nas referências.

O fluxo desacoplado validou a janela 14/7, consulta real entre origens HTTPS, geocodificação, navegação de emergência com foco, persistência de tema/idioma, contraste semântico mínimo 4,5 nas combinações verificadas, larguras 320–1280, CORS permitido e negado, falha 503 do provedor, rate limit 429 com Retry-After e erro visível com a API desligada. TLS foi verificado com CA/hostname e chave de teste, sem desabilitação global de certificados.

## Integridade e limites

Nenhum limiar da `reference-v1`, partição científica, captura arquivada, protocolo ou hash científico foi ajustado. Os testes científicos usam seus fixtures sintéticos; não realizam fitting da candidata nem reconstroem a campanha perdida. Melhor comunicação sobre chuva não é prova de ganho preditivo.

A primeira tentativa de varredura com socket Docker foi rejeitada pela aprovação automática por conceder controle amplo ao scanner. A análise concluída utilizou arquivos de imagem exportados e containers sem acesso ao socket. As chaves/certificados locais eram sintéticos e exclusivos dos testes; não foram incorporados ao código distribuído.

A aprovação local não substitui os workflows no commit remoto: histórico Git completo/Gitleaks, homologação integral de rotação de credenciais e demais checks de publicação precisam rodar na integração. Leitor de tela com usuários reais, benchmark em rede móvel, otimização das imagens de fundo e validação física do firmware continuam trabalhos próprios, sem serem apresentados como concluídos.

## Evidências e reprodução

Os logs e relatórios desta rodada estão na pasta de trabalho externa, com prefixo `qc-`: pytest final, Vitest, ESLint, Ruff, mypy, builds, audit, segurança HTTP e navegadores. Os relatórios JSON de Trivy/Gitleaks e a evidência HTTPS foram preservados fora dos arquivos históricos. Um manifesto registra hashes e lista os arquivos alterados; arquivos gerados, certificados, caches e arquivos de imagem não fazem parte do pacote de integração.

Reprodução: `npm ci --ignore-scripts`, `npm test`, `npm run lint -- --max-warnings 0`, `npm run build`, `npm audit`; no backend, `pytest -q -W error`, `ruff check src tests --ignore EXE002` e `mypy src`, com Redis descartável próprio. Executar os gates de navegador/segurança previstos na CI e construir as imagens novamente para verificação do candidato.

**Conclusão:** correções e refatoração entregues localmente, com bloqueios iniciais eliminados e regressão aprovada. Pacote apto a seguir para revisão e CI na develop; sem merge ou deploy implicados por este parecer.
