---
name: validacao-sensores
description: Orienta architect, tester, developer e reviewer na escolha e configuração de sensores (ArchUnit, lint, Playwright, SAST, etc.) com foco em segurança, performance, UI/UX e arquitetura hexagonal — menos falsos positivos, comandos rápidos na IU. Use ao preencher Validação da IU, plano de testes, revisão ou quando o escopo tocar camadas, auth, desempenho ou tela.
---

# Validação por sensores

O **developer** executa os comandos da § Validação da IU (workflow 03). O **reviewer** julga diff + sensor; pode reexecutar se duvidoso. Esta skill não desloca sensores para o reviewer.

## Prioridades do produto (ordem de bloqueio)

1. **Segurança** — auth, autorização, dados sensíveis, injeção, dependências vulneráveis.
2. **Arquitetura limpa / hexagonal** — domínio isolado; portas e adaptadores; sem acoplamento estrutural novo.
3. **UI/UX** — fluxo utilizável, acessibilidade básica, contrato visual; não pixel-perfect em todo bloco.
4. **Performance** — só quando o REQ/IU declarar não funcional de desempenho; evitar micro-benchmark em toda entrega.

Falso positivo ou achado **médio** de ferramenta **não** substitui julgamento: registrar na revisão como sugestão salvo violação clara das prioridades acima.

## Referências por tema

| Tema | Arquivo |
|------|---------|
| Hexagonal, camadas, ArchUnit | [referencia-arquitetura.md](referencia-arquitetura.md) |
| Segurança, SAST, dependências | [referencia-seguranca.md](referencia-seguranca.md) |
| Desempenho e carga | [referencia-performance.md](referencia-performance.md) |
| Tela, Playwright, acessibilidade | [referencia-ui-ux.md](referencia-ui-ux.md) |

## Papel × momento

| Papel | Ação |
|-------|------|
| **Architect** | Na IU, liste só sensores **atingidos pelo bloco**; marque risco; não copie suíte inteira do README. |
| **Tester** | Testes que falham pelo motivo certo; ArchUnit/E2E só se a IU pedir. |
| **Developer** | Roda **apenas** linhas da Validação; saída curta; não cola relatório gigante no chat. |
| **Reviewer** | Bloqueia em CRÍTICO/ALTO alinhado às quatro prioridades; ruído de Sonar genérico ≠ ALTO. |

## Regras anti-ruído (todas as ferramentas)

- **Escopo por entrega:** testes e análise limitados a pacotes/módulos/pastas do bloco (`-Dtest=`, `--grep`, `paths` no Sonar só em CI de PR).
- **Uma linha por sensor na IU** — comando copy-paste; esperado: sucesso.
- **Bloqueio:** só o que o REQ ou a arquitetura já tratam como inegociável; o resto é warning ou CI noturno.
- **Ambiente:** rule `12-testes-isolados-sem-residuos`; rule `11-integracao-dev-fake-prod-real` em scans que exigiriam OAuth real em `dev`.
- **Sonar / scan pesado:** preferir pipeline CI; na IU local, só se risco ALTO ou gate explícito no REQ.

## Modelo de § Validação (copiar na IU)

```markdown
Obrigatório neste bloco:
- `[unit + área]` — sucesso
- `[compile ou lint do módulo]` — sucesso

Conforme este bloco (incluir só o que mudou):
- `[ArchUnit ou lint de camada]` — sucesso  # ver referencia-arquitetura
- `[Playwright grep @critico]` — sucesso     # ver referencia-ui-ux
- `[npm audit --audit-level=high]` — sucesso # ver referencia-seguranca; só se tocou deps

Fora deste bloco (CI, não developer):
- Sonar quality gate, E2E completa, k6 — ver README CI
```

Abra a referência do tema **antes** de inventar comando novo.