# ClimaPrev — frontend

Aplicação Vue 3, TypeScript e Vite que consome a API HTTP/JSON em `/api/v1`. A pasta tem testes, build, Dockerfile, configuração Nginx e Compose próprios. O desenvolvimento local requer Node.js 22 ou superior.

A `develop2` usa a base `9fd99b7` de 28/10/2026. A atualização desta branch é documental. Os recursos e resultados de testes descritos abaixo se referem à [integração de 02/12/2026 na `develop`](https://github.com/0SunnyBoy/climaprev/commit/5549d88aa7f122e0d62d726b87f1d89e9b8212f5). A disponibilidade desses recursos e a validação na `develop2` seguem pendentes. Consulte o [estado do projeto](../docs/projeto/STATE.md), o [relatório de pendências](../docs/contexto/RELATORIO-PENDENCIAS-2026-10-20.md) e a [validação da integração](../docs/operacoes/conclusao-qualidade-refatoracao-2026-12-02.md).

## Principais mudanças integradas na `develop`

### Aparência e experiência

- A interface ganha uma paleta para cada período do dia em modo claro e escuro. As ilustrações panorâmicas do céu acompanham a manhã, o entardecer e a noite, com movimento sutil na rolagem. O seletor de tema usa ícones animados de sol e lua.
- O formulário, o painel de resultados e o seletor de tema usam superfícies translúcidas com desfoque. O formulário tem cantos arredondados, estados de foco visíveis e menus animados para tipo de busca, unidade de temperatura e sugestões de cidade.
- O resultado abre com um resumo do risco e um ícone meteorológico. As cores dos níveis facilitam identificar o risco sem depender apenas da cor, pois o nível também aparece por escrito. **Ver detalhes do período** reúne os dias de maior atenção, os fatores de risco, a previsão diária, os alertas oficiais e a metodologia.
- O resumo mantém visíveis os avisos de dados incompletos e de prioridade oficial, quando aplicáveis, e uma ressalva curta sobre a estimativa. A confirmação de dados completos fica em **Ver detalhes do período**, preservando a leitura inicial enxuta.
- Os dados aparecem em cascata. A página rola até o resultado e acompanha a abertura dos detalhes, voltando à posição anterior quando são recolhidos.

### Implementação

- [useTheme.ts](src/composables/useTheme.ts) usa o relógio local do navegador para alternar entre dia (06h–17h), entardecer (17h–19h) e noite (19h–06h). A escolha de tema é salva em localStorage, com a preferência do sistema como padrão.
- [RiskSummary.vue](src/components/RiskSummary.vue) escolhe o ícone com base nos códigos meteorológicos mais significativos do período e usa o fuso da localidade consultada para as variantes noturnas. A apresentação reaproveita os dados da API sem alterar seu contrato.
- [styles.css](styles.css) concentra as paletas e transições. `MotionRegion.vue` anima mudanças de altura com ResizeObserver e Web Animations API. `ClimateBackdrop.vue` agrupa as atualizações do fundo por quadro com requestAnimationFrame.
- As animações respeitam prefers-reduced-motion. O controle dos detalhes funciona por teclado e informa seu estado ao leitor de tela. A interface usa Vue 3, TypeScript e Vite, sem biblioteca adicional de animação.

## Desenvolvimento local

Com a API local em execução, use nesta pasta `npm ci --ignore-scripts` e `npm run dev`. Por padrão, Vite encaminha as chamadas para `http://127.0.0.1:8000`. Para outro backend, configure `API_PROXY_TARGET` em `.env.local`; essa variável pertence apenas ao servidor de desenvolvimento. A API pode ser executada separadamente seguindo `docs/arquitetura/desacoplamento-2026-10-20.md` na raiz do projeto.

## API em origem diferente

Configure `VITE_API_BASE_URL=https://api.exemplo.com` antes de `npm run build`. Aceita somente origem HTTP(S), sem caminho, credenciais, query ou fragmento. O `/api/v1` continua definido no cliente. Essa variável é pública e incorporada ao bundle: mudar o destino exige reconstruir a interface. Não inclua segredos nela.

Para Docker, defina a mesma variável no ambiente e execute `docker compose -p climaprev-web up -d --build` nesta pasta. O Compose próprio exige a origem da API e não inicia um backend. A imagem gera CSP permitindo conexão à origem exata configurada e remove os proxies que dependiam do hostname Docker `app`. HTTPS no navegador requer API HTTPS para evitar bloqueio por conteúdo misto. O Compose local publica apenas em `127.0.0.1:8080`; exposição externa/TLS deve ser configurada no ambiente de implantação.

Para hospedagem estática externa, publique `dist/` e configure no host a CSP equivalente; o gerador Nginx é executado pelo Dockerfile, não pelo simples `npm run build`.

O backend deve permitir explicitamente a origem da interface via `CLIMAPREV_CORS_ALLOW_ORIGINS` e aceitar seu próprio hostname via `CLIMAPREV_ALLOWED_HOSTS`. Não habilite wildcard em produção. O cliente não envia cookies e não implementa autenticação de consumidores.

## Executar frontend e API juntos

Na raiz do repositório, execute `docker compose up -d --build` e abra [localhost:8080](http://localhost:8080/). Para reconstruir só a interface com a API já em execução, use `docker compose up -d --build --no-deps frontend`.

Sem `VITE_API_BASE_URL`, a interface usa URLs relativas. O Compose da raiz mantém Nginx encaminhando à API na mesma origem, sem precisar de CORS. O Compose de design injeta `API_PROXY_TARGET=http://app:8000`. Os dois modos preservam o mesmo contrato da API.

Validação: `npm test`, `npm run lint` e `npm run build`.

Validação end-to-end do desacoplamento: `tests/docker/decoupling/README.md` na raiz. O gate aprovado usa API real em outra origem HTTPS, verifica erros/CORS/cooldown e funcionamento da interface durante parada da API. Não exige separar repositórios.

## Manutenção de 30/10/2026

`App.vue` reutiliza `toRiskQueryPayload`; o formulário compartilha o mesmo limite final entre o campo e a validação. 61 testes frontend, lint, tipagem e build aprovados com Node.js 22. [Relatório transversal](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/refatoracao-controle-d7-2026-10-30.md).

## Ocorrência de chuva

O resultado mostra, acima da estimativa de risco, os avisos informativos `weather_notices` recebidos da API, sem confundi-los com risco de chuva intensa. Cada cartão diário reúne acumulado e probabilidade máxima prevista. Respostas antigas sem o novo campo continuam aceitas. Os critérios estão em [avisos meteorológicos](../docs/weather-notices.md).

## Destaques datados por medição

O bloco **Destaques do período**, acima da estimativa de risco, usa `weather_outlook` para mostrar picos horários de precipitação e rajadas, inclusive faixas de menor intensidade, com todas as datas empatadas. Outras medições e fontes ficam recolhidas. Não se faz média entre dias para esconder picos, nem se atribui uma escala oficial de risco à temperatura absoluta ou umidade média. Veja [fontes e adaptações](../docs/weather-notices.md).

## Qualidade e refatoração — 02/12/2026

O lock auditado ficou sem vulnerabilidades; build, 86 testes e ESLint com zero avisos passaram. `vue-tsc` 3.3.14 e overrides restritos de `js-beautify` (editorconfig 4.0.2/glob 15.0.0) corrigem a cadeia de desenvolvimento; reavaliar os overrides quando o upstream atualizar.

Rolagem compartilhada em `usePanelScroll`, ícone isolado e datas de condições calculadas reativamente reduzem responsabilidades repetidas. Os gates verificam os controles atuais por teclado e aceitam somente o catálogo conhecido de referências HTTPS. O [relatório final](../docs/operacoes/conclusao-qualidade-refatoracao-2026-12-02.md) registra escopo, evidências e limites.
