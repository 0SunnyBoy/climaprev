# Frontend Rework

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

## Revisão da experiência — consolidação de 02/12/2026

**Situação em 02/12/2026:** os incrementos de frontend e avisos foram implementados e verificados na cópia local para revisão. A atualização documental não incorpora esses arquivos de código ao GitHub nem os qualifica como release/produção. A referência remota consultada foi `develop@064444b2fd07bc839364060bd8e99a45ccfc2461`. A integração funcional e seus checks no SHA de destino continuam pendentes.

O incremento local acrescenta céu/paletas por horário, animações, resumo progressivo, avisos essenciais e destaques por data. Completude positiva e medições adicionais ficam recolhidas; dados parciais, prioridade oficial e ressalva permanecem visíveis quando aplicáveis. A limitação de até três acontecimentos é planejamento futuro, não regra já implementada.

[Incremento e comportamento](../frontend/incrementos-2026-12-02.md) · [Planejamento atual](../planejamento/avisos-contextualizados/roadmap.md) · [Estado](../projeto/STATE.md) · [Validação](../operacoes/validacao-incrementos-2026-12-02.md)

## Referência anterior à revisão de dezembro

O texto abaixo preserva a referência anterior. Onde houver versões, contagens ou contratos conflitantes, a consolidação acima e o STATE distinguem o estado local do remoto. Exemplos antigos precisam respeitar a janela14/7 vigente.

> **Revisão contextual — 30/10/2026.** [Estado vigente](../projeto/STATE.md) · [RDP](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md) · [Refatoração e D+7](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/operacoes/refatoracao-controle-d7-2026-10-30.md). Versão 0.1.0, janela 14/7, reference-v1 ativa; infraestrutura D+7 separada implementada e desativada. Piloto v5 preservado. Resultados e decisões anteriores neste documento são registros históricos e não qualificam automaticamente novos commits.

<!-- estado-vigente-2026-10-20 -->
> **Sincronização documental — 20/10/2026.** Documentação de referência: o [STATE vigente](../projeto/STATE.md) e o [RDP atualizado](../contexto/RELATORIO-PENDENCIAS-2026-10-20.md) definem versão, implementações, prioridades e pendências atuais. Contagens, prioridades e afirmações datadas anteriores permanecem históricas; não comprovam o estado atual nem autorização de ajuste/publicação.
>
> Frontend independente com contexto Docker/Compose/Nginx próprios e VITE_API_BASE_URL validado no build. Calendário hoje UTC até +6, contexto/foco após emergência, teclado/ARIA, tema/idioma e erros traduzidos reativos revisados. 27 testes frontend e gate HTTPS aprovados; leitor de tela manual pendente.

## Objetivo

O frontend do ClimaPrev foi migrado de JavaScript nativo com manipulação
imperativa do DOM para Vue 3 com TypeScript estrito e Vite. A migração mantém o
contrato público da API, a linguagem visual, os requisitos de acessibilidade e
os fluxos de consulta existentes.

## Stack atual

- Vue 3 com Composition API;
- TypeScript em modo `strict`;
- Vite para desenvolvimento e build;
- Vitest para testes unitários;
- ESLint com suporte a Vue e TypeScript;
- Nginx como runtime estático;
- Docker multi-stage: Node compila e Nginx serve somente `dist`.

## Estrutura

```text
frontend/
  src/
    components/
      DataQualityNotice.vue
      ForecastDayCard.vue
      ForecastResult.vue
      LocationAutocomplete.vue
      OfficialAlerts.vue
      QueryForm.vue
      QueryStatus.vue
      RiskSummary.vue
    composables/
      useLocationSearch.ts
      useRiskQuery.ts
    services/
      api.ts
      api.test.ts
    types/
      api.ts
      query.ts
    utils/
      formatters.ts
    App.vue
    main.ts
  index.html
  styles.css
  package.json
  package-lock.json
  tsconfig.json
  vite.config.ts
  vitest.config.ts
  Dockerfile
```

## Responsabilidades

`App.vue` coordena o fluxo da tela, o status da consulta, o cooldown de rate
limit e a integração entre formulário e resultado.

`QueryForm.vue` preserva os campos de cidade, coordenadas, período e unidade de
temperatura. A validação nativa do navegador continua sendo utilizada, com a
regra adicional de período máximo de sete dias.

`LocationAutocomplete.vue` e `useLocationSearch.ts` isolam o debounce, o
cancelamento da busca anterior e a seleção de localidades.

`useRiskQuery.ts` encapsula timeout de dez segundos, cancelamento, substituição
de requisições antigas e descarte de respostas obsoletas.

`services/api.ts` é a fronteira de rede. Ele mantém requisições same-origin,
`credentials: omit`, `POST` para risco, validação runtime da resposta e
tratamento tipado de erros.

`ForecastResult.vue` compõe os componentes de qualidade dos dados, risco,
previsão diária e alertas oficiais. A renderização usa interpolação Vue, sem
`innerHTML` ou execução de conteúdo recebido da rede.

O `styles.css` existente foi preservado como folha global e importado pelo
entrypoint Vue para manter a identidade visual durante a migração.

## Build e execução

Na pasta `frontend/`:

```bash
npm ci
npm run typecheck
npm run lint
npm run test
npm run build
```

O build gera `frontend/dist/`. A imagem `frontend/Dockerfile` executa esse
build em uma etapa Node e copia somente os arquivos estáticos para uma imagem
Nginx final. O `docker-compose.yml` constrói essa imagem e publica a interface
em `127.0.0.1:8080`.

O Nginx serve `/` e `/assets/` e encaminha apenas as rotas públicas de API e
health previstas na configuração. Os nomes de assets são gerados pelo Vite e
podem conter hash; por isso os testes descobrem os recursos a partir do HTML,
em vez de depender de nomes fixos.

O Compose de homologação também constrói a imagem `frontend/Dockerfile` e
monta apenas sua configuração de entrada TLS. Assim, local e homologação usam
o mesmo `dist`, enquanto cada ambiente mantém seu próprio proxy e política de
transporte.

## Paridade preservada

- consulta por cidade;
- consulta por coordenadas;
- autocomplete de localidades;
- período de até sete dias;
- Celsius e Fahrenheit;
- timeout e cancelamento;
- proteção contra respostas antigas;
- tratamento de rede, validação, indisponibilidade e rate limit;
- identificação da requisição;
- fonte, horário e qualidade dos dados;
- previsão desatualizada;
- separação entre risco estimado e alerta oficial;
- navegação por teclado, foco e live region;
- responsividade e ausência de armazenamento local da consulta.

## Verificações executadas

- `npm run lint`;
- `npm run typecheck`;
- `npm run test`;
- `npm run build`;
- teste estático de segurança do frontend;
- teste do contrato de `POST /api/v1/risk`;
- validação de identidade e proxy Nginx local;
- `docker build -f frontend/Dockerfile .`;
- `nginx -t` dentro da imagem com o alias de rede necessário para o upstream
  Docker `app`.

## Decisões de escopo

Pinia, Nuxt, biblioteca visual pesada, autenticação, histórico e notificações
não foram introduzidos. O estado atual é local à tela e aos composables; uma
store global só será adicionada quando houver mais de uma tela ou estado
compartilhado real.
