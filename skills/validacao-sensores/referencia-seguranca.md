# Sensores — segurança

Foco: **superfície de ataque e dados sensíveis**, não score estético do Sonar.

## O que bloqueia (ALTO)

- Endpoint ou caso de uso sem autenticação/autorização onde o REQ exige.
- Segredo commitado ou logado (token, senha, PII em `info`).
- SQL/command injection por concatenação; validação de entrada ausente na borda.
- Dependência com CVE **high/critical** em módulo tocado (com upgrade viável).
- CORS, JWT ou sessão configurados de forma que bypassa a regra do REQ.
- Mass assignment ou IDOR no fluxo implementado no bloco.

## O que não bloquear só por ferramenta

- CVE em dependência **transitiva não usada** ou em devDependency sem runtime — registrar e agendar; usar `npm audit --production`, OWASP scope runtime.
- Sonar “security hotspot” genérico sem exploit no fluxo do bloco.
- Falta de rate limit em endpoint interno se REQ não pediu.
- Warnings de crypto “weak” em código de teste ou fake adapter (`dev`).

## Ferramentas

| Ferramenta | IU (developer) | CI |
|------------|----------------|-----|
| **Unit/integration de segurança** | `@WithMockUser`, teste 401/403, validação de input | Mesma suíte |
| **OWASP Dependency-Check / npm audit** | `npm audit --audit-level=high --production` só se `package.json`/`pom` mudou | Full scan |
| **Semgrep / CodeQL** | Regras `p/security-audit` em paths do diff | PR |
| **Sonar** | Evitar na IU salvo gate release | Quality gate + security hotspots revisados humanamente |
| **git-secrets / hook** | Já em `~/.cursor/hooks` para shell destrutivo; leitura `.env` negada se configurado | — |

### Comandos enxutos (exemplos)

```bash
npm audit --audit-level=high --production --json 2>/dev/null | node -e "const d=JSON.parse(require('fs').readFileSync(0,'utf8')); process.exit((d.metadata?.vulnerabilities?.high||0)+(d.metadata?.vulnerabilities?.critical||0)>0?1:0)"
```

```bash
./mvnw -q test -Dtest='*Security*' -DfailIfNoTests=false
```

Substitua pelo padrão de nome de teste do projeto.

## Architect

- REQ: RN de permissão testável (“usuário sem papel X recebe 403”).
- IU: inclua linha de teste de auth **do fluxo do bloco**; dependência só se lockfile mudou.
- Integração externa: rule `11-integracao-dev-fake-prod-real` — scan não deve exigir OAuth real em `dev`.

## Tester

- RED com teste que falha sem a proteção (ex.: chama API sem token espera 401).
- Não escrever teste que valida header de segurança obscuro não pedido no REQ.

## Developer

- Design by security na borda; domínio com invariantes, não com anotações web.
- Não desabilitar CSRF/CORS “para passar teste” sem ADR.
- Saída de audit: se falhar, upgrade ou justificativa no handoff — não `--force` em audit.

## Reviewer

- ALTO: bypass claro, segredo no diff, auth ausente no fluxo entregue.
- Médio: CVE sem exploit no código tocado → sugestão + issue.
- Fake adapter em `dev` documentado ≠ vulnerabilidade de produção.