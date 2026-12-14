# Mapa para agentes — ~/.cursor

Workspace **`~/.cursor`** = meta-repo do harness. **Não** crie `.cursor/requisitos/`, `memoria/estado.md` de produto nem REQ de app aqui.

## Onde trabalhar

| Tarefa | Workspace |
|--------|-----------|
| Feature, bug, IU | Raiz do **repositório do aplicativo** |
| Ajustar harness global | `~/.cursor` |

## Pastas deste repo

| Caminho | Função |
|---------|--------|
| `rules/*.mdc` | Policies globais (harness sempre ativo) |
| `skills/harness/` | Orquestração, workflows, templates |
| `skills/validacao-sensores/` | Como montar § Validação (segurança, arch, UI, perf) |
| `skills/padroes-projeto/` | Defaults da pessoa (banco, domínio, API, UI, monorepo) |
| `skills/filosofia-ux-visual/` | Fluxo, shell, estados e sistema visual (filosofia transversal) |
| `guards/` | Checklists de bloqueio (ex.: `ux-produto.md` para designer/reviewer) |
| `agents/` | Subagents architect, designer, developer, tester, reviewer (`model: inherit`; orquestrador passa slug na Task e faz fallback se sem cota) |
| `hooks.json`, `hooks/` | Gates de shell e leitura sensível; auditoria pós-edit |
| `commands/` | Slash commands opcionais (`/status`, `/continuar`) |

## Ciclo no app

1. Leia `~/.cursor/skills/harness/SKILL.md` (harness **sempre ligado**; pausa só com `CANCELADO` no app).
2. Memória: `<app>/.cursor/memoria/estado.md`.
3. REQ/IU: `<app>/.cursor/requisitos/`, `<app>/.cursor/tecnico/`.
4. § Validação da IU → `validacao-sensores`; modelagem → `padroes-projeto`.

Override: `<app>/.cursor/workflows/00-orquestrador-harness.md` substitui o orquestrador global.

## Hooks

| Evento | Script | Efeito |
|--------|--------|--------|
| `beforeShellExecution` | `hooks/bloquear-destrutivo.py` | Nega force push, reset --hard, rm -rf, DROP TABLE |
| `beforeReadFile` | `hooks/bloquear-leitura-sensivel.py` | Nega `.env` real, credenciais, `.pem` |
| `afterFileEdit` | `hooks/auditar-artefato.py` | Valida `.mdc`, `hooks.json`, `hooks/*.py` neste repo |

## Limites

- Não gravar segredos neste repositório.
- Git de apps: a pessoa commita fora do ciclo (rule `07-git-fora-do-ciclo`).
- Sensores pesados (Sonar full, E2E total): preferir CI do app; ver `validacao-sensores`.

## Documentação para humanos

[skills/harness/GUIA.md](skills/harness/GUIA.md) · Plano completude: [skills/harness/docs/2026-12-09-plano-implementacao-completude.md](skills/harness/docs/2026-12-09-plano-implementacao-completude.md)