# Validação padrão — [nome do app]

Copie para `.cursor/tecnico/validacao-padrao.md` no projeto. A IU de cada bloco lista **só o subconjunto** tocado na entrega. Catálogo global: `~/.cursor/skills/validacao-sensores/`.

## Comandos base (preencher)

| Sensor | Comando | Quando na IU |
|--------|---------|----------------|
| Unit + área | `[ex.: ./mvnw -q test]` | Quase sempre |
| Compile / lint módulo | `[ex.: npm run lint]` | Mudança de código |
| ArchUnit | `[ex.: ./mvnw -q test -Dtest='*Arch*']` | Mudança estrutural |
| Auth / segurança | `[ex.: ./mvnw -q test -Dtest='*Security*']` | Fluxo com permissão |
| Playwright | `[ex.: npx playwright test --grep @critico]` | Bloco com tela |
| Audit deps | `[ex.: npm audit --audit-level=high --production]` | Lockfile mudou |

## Só CI (não em todo bloco)

- Sonar / quality gate
- E2E completa
- k6 / carga

## Ambiente de teste

- Datasource / URL: `[perfil test — não o dev do README]`
- Rule global: `12-testes-isolados-sem-residuos`