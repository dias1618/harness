# Estado

## IU

IU-HARNESS-001 — Completude do harness global (~/.cursor)

## Caminho

curto

## Status

AGUARDANDO_TESTE

## Revisão aceita

Plano em `skills/harness/docs/2026-12-09-plano-implementacao-completude.md`. E6 piloto adiado.

## Próximo papel

pessoa

## Perguntas abertas

Nenhuma

Decisão registrada: **adiar E6** — executar E1–E5 antes do piloto de sensores.

## Último veredito

E1–E5 implementados no meta-repo; aguardando validação humana.

## Último cartão

Feito:
Alterado nesta rodada:
README e mapa para agentes na raiz do harness, três comandos slash, hooks de leitura e auditoria, rules mais enxutas e pasta modelo para novos projetos.
Preciso de você:
Abrir README.md e AGENTS.md, rodar os dois comandos de verificação dos hooks no README e conferir se /status aparece no Agent com um app aberto.
Próximo:
pessoa — Seguir para E6 piloto ou correções; commit por sua conta
Resto:
E6 avaliação sensores em app (adiado)

Commit sugerido:
Título:
harness(meta): completude E1–E5 — README, hooks, rules scoped, bootstrap

Descrição:
Adiciona README.md e AGENTS.md na raiz de ~/.cursor. Versiona commands/ (status, continuar, harness). Inclui hooks beforeReadFile e afterFileEdit. Reduz alwaysApply das rules para três arquivos. Bootstrap .cursor para novos apps e template validacao-padrao. Atualiza GUIA, SKILL e workflow 01.

## Função atual

E1–E5 (bloco único)

## Funções

- [x] E0 — Orientação sensores (skill validacao-sensores + ofícios/templates)
- [x] E1 — Porta da frente (README + AGENTS + GUIA)
- [x] E2 — Slash commands versionados
- [x] E3 — Hooks leitura sensível + auditoria pós-edit
- [x] E4 — Rules enxutas e escopadas
- [x] E5 — Bootstrap `.cursor/` + template validacao-padrao.md
- [ ] E6 — Avaliação piloto sensores (matriz S-01–S-08 em app real)

## Processos do ciclo

Nenhum