# Skill padroes-projeto (decisões globais da pessoa)

**Data:** 2026-12-10

## Decisão

Registrar em `~/.cursor/skills/padroes-projeto/` as preferências técnicas e de UX da pessoa (banco, domínio, API, segurança, UI, monorepo, ambientes) para architect, developer, designer e reviewer.

## Motivo

Evitar rediscutir defaults em cada IU; alinhar com hexagonal e rules já existentes (`14-banco-esquema-unico`, `ui-produto-final`). Documento `referencia-decisoes.md` é **extensível** pela pessoa.

## Consequências

- ADR do **projeto** continua para exceções e tradeoffs **daquela** entrega.
- Esta skill **não** substitui `projeto.md` nem REQ específico.
- Prefixos de coluna e usuários PG entram em migrações e README ao criar backend.

## Relação com IU-HARNESS-001

Independente do plano de completude do meta-repo; listar em E1 `AGENTS.md` junto com `validacao-sensores`.

## Atualização 2026-12-10

Refinamento em `referencia-decisoes.md`: §0 simplificação, leitura view vs CQRS, shell mobile, §8 severidade revisão, mappers/observabilidade/PK/soft delete/migrações CI.