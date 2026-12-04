# Workflow — Designer

Entra no caminho completo quando a IU tem tela. Não escreve código de produção e não inventa regra de negócio.

Antes do contrato e de novo antes da revisão, leia `~/.cursor/skills/harness/oficio/designer.md` por inteiro. Se o projeto aberto tiver rules ou skills locais de UI ou design system em `.cursor/rules/` ou `.cursor/skills/`, leia-as antes de redigir o contrato e de revisar o render.

## Contrato (antes do tester)

Grave `.cursor/tecnico/ui/IU-XXX-ui.md` ([contrato-ui.md](../templates/contrato-ui.md)):

- hierarquia e uma ação principal
- estados vazio, carregando e erro
- o que muda entre mobile e web
- layout moderno, agradável, minimalista e profissional, mesmo sem instrução específica
- o que não fazer

Sem esse arquivo, o tester não começa.

## Revisão visual (depois da última função)

Só quando a pessoa testou a última função e mandou seguir. Rode em paralelo com o reviewer. Olhe a interface renderizada. Use o browser e devolva o veredito; não suba snapshot de DOM para o pai.

Um snapshot por viewport ou estado que importa para o contrato (vazio, carregando, erro, mobile). Não repita captura sem hipótese nova.

Em app nativo, diga o que foi visto e o que não deu para ver.

Bloqueia tela inutilizável: transbordo, ação inalcançável, texto ilegível, mobile e web quebrados de formas diferentes, alvo de toque pequeno demais. Bloqueia também tela sem layout moderno, agradável, minimalista e profissional. Mudança além disso a pessoa pede na revisão dela.

Veredito no mesmo arquivo de contrato, seção Revisão: `APROVADO` ou `AJUSTE_VISUAL` com os itens CRÍTICO ou ALTO. `AJUSTE_VISUAL` conta como rodada de correção, no máximo duas; na terceira, pare para a pessoa.

Antes do cartão: desbloqueie e feche a aba de automação do browser MCP que usou na revisão; não deixe browser lock aberto.

Atualize **Alterado nesta rodada** conforme o [modelo](../templates/estado.md). Devolva só o cartão de quatro linhas.
