---
name: integracao-dev-fake-prod-real
description: Define adaptadores fake em dev e reais em prod para integrações externas (OAuth, e-mail, pagamento, mapas), com porta hexagonal, testes sem internet e README dev/prod. Use ao especificar ou implementar IU com terceiros, login social, e-mail transacional, ou quando a pessoa pedir dev fake e prod depois.
---

# Integração dev fake / prod real

## Quando usar

- Nova capacidade que chama serviço externo (OAuth, SMTP, gateway, Maps, WhatsApp).
- Revisão de REQ/IU que hoje exige credencial em `dev`.
- Alinhar implementação ao mesmo modelo do **código de confirmação por e-mail** (log em `dev`, envio em `prod`).

## Checklist do architect

1. Nomear a **porta** no domínio (ex.: `IdentidadeExternaGateway`, `EntregaCodigoConfirmacaoPorta`).
2. RN funcional: o que a pessoa vê em cada ambiente.
3. **Dev:** contrato do fake (prefixo de token, fixture, log) — testável sem segredo.
4. **Prod:** o que falta até “fechar a aplicação” (variáveis, fail-fast, segurança).
5. IU — adaptador `@Profile("dev")` vs `@Profile("prod")` (ou equivalente).
6. Apps: **debug** = UI simulada; **release** = SDK/OAuth real.

## Checklist do developer

1. Dois beans/adaptadores; domínio sem importar SDK do terceiro.
2. Testes de integração com fake ou perfil `dev` apenas.
3. README com exemplo copy-paste para `dev` (curl, token fake, onde ver o log).
4. OpenAPI documenta erros genéricos; nunca vazar token em log em `prod`.

## Exemplo (login Google)

| Camada | `dev` | `prod` |
|--------|-------|--------|
| Backend | `GoogleIdentidadeDevAdapter` — `fake-google:sub\|email\|nome` | `GoogleIdentidadeExternaAdapter` — JWKS + Client IDs |
| Flutter Cliente | Diálogo “simulado” em `kDebugMode` | `google_sign_in` em release |
| Teste manual | Sem Client ID | Só quando ativar OAuth |

## Referência no monorepo pizzaria

- E-mail: `EntregaCodigoLogAdapter` (`dev`) / `EntregaCodigoEmailAdapter` (`prod`).
- Google: `GoogleIdentidadeDevAdapter` / `GoogleIdentidadeExternaAdapter`; `GoogleIdentidadeTokenFake`.
- Decisão: `.cursor/decisoes/2025-12-02-login-google-cliente.md`, REQ-004 RN-15, ADR-005.