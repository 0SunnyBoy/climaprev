# ClimaPrev

> **Publicação documental na develop2:** a base desta branch é `9fd99b7` (28/10/2026), anterior à develop consultada (`064444b2`, 11/11). Este lote atualiza somente documentação: não sincroniza os commits funcionais entre branches nem instala os incrementos locais. Recursos14/7 e de dezembro são contexto do projeto/cópia de revisão, não uma declaração de disponibilidade no runtime desta branch. A integração funcional e seus checks continuam pendentes.

Previsão meteorológica com avisos contextualizados: o que merece atenção, quando e por quê, com a origem e os limites da informação visíveis.

O projeto reúne interface Vue 3/TypeScript, backend Python/FastAPI e Redis. Open-Meteo fornece previsões/localidades; INMET fornece os avisos oficiais integrados. A classificação heurística `reference-v1` não substitui a comunicação das autoridades.

## Estado do desenvolvimento

Janela pública 14/7: consulta de 1 a 7 dias consecutivos entre hoje UTC e+13. Versão-base0.1.0 em desenvolvimento; não há nova release por esta atualização documental.

Em02/12/2026, a cópia local para revisão recebeu novos temas, resultado progressivo, avisos essenciais, ocorrência de chuva e destaques com datas. **Implementação e testes locais não significam integração do código remoto, deploy ou melhoria de precisão comprovada.** Consulte o [estado consolidado](docs/projeto/STATE.md) e o [registro do incremento](docs/projeto/ALTERACOES-2026-12-02.md).

O planejamento prioriza menos medições no primeiro nível e mais contexto/qualidade. A seleção de até três acontecimentos, a duração horária e novos indicadores continuam propostas. [Planejamento atual](docs/planejamento/avisos-contextualizados/roadmap.md).

[Conclusão do controle de qualidade e refatoração](docs/operacoes/conclusao-qualidade-refatoracao-2026-12-02.md): bloqueios locais resolvidos, regressão aprovada; apto a formar PR para a develop e executar CI no candidato.

## Executar

Na raiz da cópia escolhida:

```bash
docker compose up -d --build
```

Interface: `http://localhost:8080`. API: `http://localhost:8000`; saúde: `/health/ready`. A porta8000 não serve a interface. Mudanças no frontend estático exigem rebuild. Para o modo de desenvolvimento, consulte o [README do frontend](frontend/README.md).

Na implementação local do incremento, GET/POST `/api/v1/risk?include_weather_outlook=true` acrescenta avisos e picos datados. Sem a opção, a resposta fica compacta. Esse contrato deve ser integrado ao código remoto antes de ser esperado em outra instalação. [Formato e critérios](docs/weather-notices.md).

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
