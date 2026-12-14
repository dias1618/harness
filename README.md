# ~/.cursor — harness global

Repositório da **máquina de desenvolvimento** com Cursor: rules, skills, subagents e hooks compartilhados entre projetos. Não é o `.cursor/` de um app — memória de produto (REQ, IU, `estado.md`) fica **dentro de cada repositório de aplicativo**.

## O que versionar

| Entra no Git | Fica de fora |
|--------------|----------------|
| `rules/`, `skills/`, `agents/` | `skills-cursor/`, `plugins/`, `projects/`, `plans/` |
| `hooks.json`, `hooks/` | `subagents/` (estado local) |
| `commands/` | Dados de runtime do Cursor |
| `README.md`, `AGENTS.md`, `.gitignore` | |

Detalhe humano do ciclo: [skills/harness/GUIA.md](skills/harness/GUIA.md).

## Skills principais

| Pasta | Uso |
|-------|-----|
| [skills/harness/](skills/harness/) | Ciclo architect → tester → developer → reviewer (+ designer) |
| [skills/validacao-sensores/](skills/validacao-sensores/) | Sensores na § Validação da IU |
| [skills/padroes-projeto/](skills/padroes-projeto/) | Padrões técnicos e UX da pessoa |
| [skills/filosofia-ux-visual/](skills/filosofia-ux-visual/) | Filosofia de fluxo e visual (tokens no contrato de cada app) |
| [guards/ux-produto.md](guards/ux-produto.md) | Checklist ALTO/médio para telas |

## Outra máquina

```bash
git clone <seu-remote> ~/.cursor
# ou só pull se já for clone
cd ~/.cursor && git pull
```

Reabra o Cursor. Projetos abertos passam a usar as rules/skills globais.

## Verificação rápida dos hooks

```bash
cd ~/.cursor
python3 -m py_compile hooks/*.py
python3 -c "import json; json.load(open('hooks.json'))"
```

## Commits

O harness **não** commita por você. Sugestões de mensagem aparecem no portão `AGUARDANDO_TESTE` dos apps.