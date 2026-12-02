# Pendências vigentes do ClimaPrev

> **Integração na develop — 02/12/2026:** esta entrega reúne o código revisado e sua documentação. A publicação documental anterior na develop2 permanece separada. Qualificação local aprovada; consultar a CI do commit publicado antes de promoção ou deploy.

Consolidação em 02/12/2026. O nome do arquivo é mantido para preservar links. [Estado](../projeto/STATE.md) · [Planejamento](../planejamento/avisos-contextualizados/roadmap.md)

| Prioridade | Pendência | Condição de conclusão |
|---|---|---|
| P0 |Integração do incremento local no código remoto |Diff revisado e checks no SHA de destino; documentação não substitui código |
| P0 |Proveniência científica perdida |Recuperar conjunto original para auditoria ou definir campanha complementar distinta, preservando perdas |
| P1 |Avisos contextualizados |Política de seleção, datas, motivos, qualidade e aceite com usuários |
| P1 |Acessibilidade real |Leitor de tela PT/EN, teclado, movimento reduzido e responsividade verificados |
| P1 |Dependências e performance |Tratar audit/avisos, medir imagens e animações em rede/dispositivo representativos |
| P1 |Dados horários e novo catálogo |Semântica/coleta para umidade mínima, sensação térmica e UV, com critérios aplicáveis |
| P1 |Validação preditiva |Observações pareadas, cobertura, falsos alarmes/eventos perdidos e avaliação temporal separada |
| P2 |Operação e distribuição |Hospedagem, monitoramento, licença/atribuições e condições de serviço definidas |
| Experimental |Compostos e MLP |Alvo, dados, baselines e ganhos demonstrados antes da adoção |

## Situação dos incrementos

As mensagens retiradas do resumo foram reintegradas na cópia local. Os testes locais atuais passaram no escopo registrado; não afirmar que toda a suíte científica remota passou novamente. O resumo meteorológico acrescenta contexto, mas não precisão comprovada. [Checks](../operacoes/validacao-incrementos-2026-12-02.md).

## Bloqueios preservados

Reference-v1 continua ativa. A ausência de ledger/arquivos após a formatação impede afirmar quantas capturas faltam. Não converter CSV observacional em previsão arquivada. Não há E2/E3, candidata promovida ou experimento D+7 reaberto por esta documentação.

## Histórico

[Registros até 30/10](https://github.com/0SunnyBoy/climaprev/blob/064444b2fd07bc839364060bd8e99a45ccfc2461/docs/contexto/RELATORIO-PENDENCIAS-2026-10-20-REGISTROS-ATE-2026-10-30.md) e [registro do README de 11/11](../projeto/README-REGISTRO-2026-11-11.md) preservam decisões e contagens anteriores.
