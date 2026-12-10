# Skill validacao-sensores

**Data:** 2026-12-09  
**Contexto:** Lacunas de orientação a Sonar, ArchUnit, Playwright etc. sem mudar o fluxo dev → portão → reviewer.

## Decisão

Criar skill global `~/.cursor/skills/validacao-sensores/` com SKILL.md e quatro referências (arquitetura, segurança, performance, UI/UX). Architect, tester, developer e reviewer apontam para ela ao montar ou julgar sensores.

## Motivo

- Reduzir falsos positivos: escopo por bloco, severidade alinhada a quatro prioridades do produto.
- Manter rapidez: sensores pesados (Sonar full, E2E total) preferencialmente em CI.
- Preservar fluxo atual: developer executa § Validação; reviewer não vira executor exclusivo.

## Consequências

- IU e plano de testes devem citar comandos explícitos; skill não substitui linha na IU.
- Projetos ainda precisam configurar ferramentas no repo (ArchUnit deps, Playwright config).
- Revisão continua humana para UI via designer na última entrega com tela.

## Alternativas recusadas

- Mover sensores (exceto unit) só para o reviewer — feedback tardio após portão humano.
- Rule always-on listando ferramentas — carga de contexto e duplicação com skill.