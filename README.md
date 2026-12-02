# ClimaPrev

> **Integração na develop — 02/12/2026:** esta entrega reúne o código revisado e sua documentação. A publicação documental anterior na develop2 permanece separada. Qualificação local aprovada; consultar a CI do commit publicado antes de promoção ou deploy.

Previsão meteorológica com avisos contextualizados: o que merece atenção, quando e por quê, com a origem e os limites da informação visíveis.

O projeto reúne interface Vue 3/TypeScript, backend Python/FastAPI e Redis. Open-Meteo fornece previsões/localidades; INMET fornece os avisos oficiais integrados. A classificação heurística `reference-v1` não substitui a comunicação das autoridades.

## Estado do desenvolvimento

Janela pública 14/7: consulta de 1 a 7 dias consecutivos entre hoje UTC e+13. Versão-base0.1.0 em desenvolvimento; não há nova release por esta atualização documental.

Em 02/12/2026, a develop recebeu novos temas, resultado progressivo, avisos essenciais, ocorrência de chuva e destaques com datas. **A integração mantém a distinção entre validação local, CI remota, deploy e precisão demonstrada.** Consulte o [estado consolidado](docs/projeto/STATE.md) e o [registro do incremento](docs/projeto/ALTERACOES-2026-12-02.md).

O planejamento prioriza menos medições no primeiro nível e mais contexto/qualidade. A seleção de até três acontecimentos, a duração horária e novos indicadores continuam propostas. [Planejamento atual](docs/planejamento/avisos-contextualizados/roadmap.md).

[Conclusão do controle de qualidade e refatoração](docs/operacoes/conclusao-qualidade-refatoracao-2026-12-02.md): bloqueios locais resolvidos, regressão aprovada; integrado nesta entrega na develop; consultar a CI do commit.

## Executar

Na raiz da cópia escolhida:

```bash
docker compose up -d --build
```

Interface: `http://localhost:8080`. API: `http://localhost:8000`; saúde: `/health/ready`. A porta8000 não serve a interface. Mudanças no frontend estático exigem rebuild. Para o modo de desenvolvimento, consulte o [README do frontend](frontend/README.md).

Nesta implementação, GET/POST `/api/v1/risk?include_weather_outlook=true` acrescenta avisos e picos datados. Sem a opção, a resposta fica compacta. Instalações precisam usar este código atualizado para oferecer o contrato expandido. [Formato e critérios](docs/weather-notices.md).

## Documentação

- [Índice geral](docs/README.md), [estado](docs/projeto/STATE.md), [pendências](docs/contexto/RELATORIO-PENDENCIAS-2026-10-20.md) e [roadmap](docs/projeto/ROADMAP.md).
- [Incrementos do frontend](docs/frontend/incrementos-2026-12-02.md), [validação local](docs/operacoes/validacao-incrementos-2026-12-02.md) e [parâmetros meteorológicos](docs/parametros-meteorologicos.md).
- [Arquitetura](docs/arquitetura/arquitetura.md), [fluxos](docs/arquitetura/fluxos.md) e [operação](docs/operacoes/operations.md).
- [Planejamento de avisos contextualizados](docs/planejamento/avisos-contextualizados/roadmap.md).
- [Referência histórica do README](docs/projeto/README-REGISTRO-2026-11-11.md) e [índice de contexto](docs/contexto/README.md).

## Repositórios e limites

Este repositório contém a aplicação principal e a pesquisa. A distribuição independente do backend está em [ClimaPrev-API](https://github.com/0SunnyBoy/ClimaPrev-API); o firmware fica exclusivamente em [ClimaPrev-Embedded](https://github.com/0SunnyBoy/ClimaPrev-Embedded).

A pesquisa da candidate-1 continua sem superioridade confirmada. O acervo operacional do piloto está ausente após a formatação; CSVs isolados não permitem reconstruir previsões arquivadas ou confirmar a cota. Não há campanha concluída nem nova previsão retroativa por esta entrega. [Bloqueio registrado](docs/operacoes/piloto-bloqueio-pos-formatacao-2026-11-27.md).

Melhorias de comunicação não comprovam maior precisão meteorológica. Dados ausentes não viram zero, cache antigo é identificado e percentuais de confiança exigem método/validação próprios.
