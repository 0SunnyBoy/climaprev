# Publicação funcional na develop — 02/12/2026

Por solicitação explícita do usuário, a versão local revisada é publicada diretamente na develop, sobre `064444b2fd07bc839364060bd8e99a45ccfc2461`, sem substituir a base pela develop2.

Inclui frontend progressivo/temas, avisos informativos de chuva e picos datados, contrato expandido opcional, refatoração, testes, dependências corrigidas e imagens Docker atualizadas. Não inclui segredos, certificados, caches, node_modules, arquivos de imagem Docker exportados ou acervo operacional do piloto.

Validação local: 1.246 testes Python, 86 frontend, build, Ruff e mypy passaram; lint sem erros/avisos e audit npm zerado. Gates de navegador, segurança HTTP e fluxo HTTPS desacoplado passaram; imagens finais sem achados HIGH/CRITICAL no Trivy. Consulte a CI do commit publicado para qualificação remota.

O relatório de conclusão documenta a revisão anterior e os limites. A API desacoplada e o firmware não são publicados por esta entrega. Main e develop2 não recebem este pacote funcional. Reference-v1, protocolos científicos e arquivos históricos de evidência permanecem preservados.

Não houve deploy, fitting, confirmação científica ou promoção da candidata.
