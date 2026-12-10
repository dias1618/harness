# Rules globais com escopo (alwaysApply reduzido)

**Data:** 2026-12-10  
**IU:** IU-HARNESS-001 — entrega E4

## Decisão

Manter **três** rules com `alwaysApply: true`: `00-conversa`, `01-gatilhos-harness`, `07-git-fora-do-ciclo`. Demais policies passam a `alwaysApply: false` com `description` gatilho e/ou `globs` por tipo de arquivo.

`00-conversa` enxuta; portões e formulário concentrados em `skills/harness/SKILL.md`.

## Motivo

Reduzir carga de contexto em chats que não editam SQL, testes ou UI; alinhar a Harness Score CTX-05 e análise de completude.

## Consequências

- Implementação harness depende de ler `SKILL.md` e ofícios (já obrigatório).
- Rules 02, 03, 06, 11, 13 entram por relevância do agente na sessão de ciclo — risco mitigado por `01-gatilhos` mandando ler a skill.

## Rollback

Restaurar `alwaysApply: true` nos `.mdc` anteriores se políticas forem ignoradas fora de glob.