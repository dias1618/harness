# Sensores — UI e UX

Foco: **fluxo utilizável, contrato visual e acessibilidade essencial** — alinhado a `ui-produto-final`, `filosofia-ux-visual`, `guards/ux-produto.md`, designer e rules `04`/`09`/`20`/`21`.

## O que bloqueia (ALTO)

- Fluxo do bloco inutilizável ou fora do contrato visual aprovado (reviewer + designer visual).
- Ação principal inacessível (sem label, botão não focável, contraste impeditivo no fluxo crítico).
- Regressão E2E no **caminho feliz** do bloco (login → ação → feedback esperado).
- Erro de API sem feedback na UI onde o REQ pediu mensagem clara.

## O que é sugestão (não bloquear por ferramenta)

- Diferença pixel de 2px, fonte 1px fora do token se layout continua profissional.
- Lighthouse acessibilidade &lt; 100 em item não crítico.
- Playwright flake por animação — corrigir estabilidade, não expandir escopo.

## Ferramentas

| Ferramenta | Uso enxuto | Falso positivo |
|------------|------------|----------------|
| **Playwright** | 1 spec por **entrega revisável**; `grep` tag `@critico` ou nome do fluxo | Não rodar suite inteira na IU; `data-testid` estáveis |
| **Testing Library** | Unit de componente crítico (form, estados vazio/erro) | Não testar implementação interna |
| **axe-core** | `expect(await axe(page)).toHaveNoViolations()` só em páginas do bloco | Ignorar regras `color-contrast` em ícone decorativo se documentado |
| **Visual regression** | Opcional CI; não default em todo bloco | Baseline manual |

### Comandos típicos na IU

```bash
npx playwright test e2e/fluxo-pedido.spec.ts --project=chromium
```

```bash
npx playwright test --grep @critico
```

Requer app acessível na URL de teste (`baseURL` em config de **teste**, dados isolados — rule `12`).

`servidor_persiste_ate_teste: sim` na IU se você testa manualmente no portão; o sensor E2E do developer usa one-shot com `webServer` do Playwright quando possível.

## Architect

- **O que a pessoa abre e experimenta** na IU = roteiro do Playwright mínimo.
- Com front no escopo: mesmo bloco backend + tela (rule `13`).

## Tester

- Testes de domínio no tester; E2E/axe quando a IU listar na Validação.
- RED em unit; E2E pode entrar em RED se spec existir antes da UI — senão developer adiciona spec no mesmo bloco com IU explícita.

## Designer

- Contrato visual é fonte para o reviewer visual; Playwright valida **fluxo e presença**, não substitui revisão de render.

## Developer

- Shell e rotas de produto final; estados vazio/erro/carregamento coerentes.
- `getByRole` / `getByLabel` preferidos a seletores frágeis.

## Reviewer

- ALTO: fluxo quebrado ou contraste com REQ/contrato.
- Playwright verde + diff alinhado ≠ dispensar designer na última entrega com tela.