# Plano de implementação — completude do harness global

**IU interna:** `IU-HARNESS-001` (meta; não é produto em `.cursor/requisitos/` de app).  
**Origem:** [análise 2026-12-09](2026-12-09-analise-completude-vs-ecossistema.md).  
**Executor:** agente do chat (caminho **curto** por bloco: implementação + verificação; sem código de app).  
**Workspace:** `~/.cursor` (repositório do harness global).

**Atualização 2026-12-09:** o harness ficou **sempre ativo** (`01-gatilhos-harness`, `SKILL.md`, `GUIA.md`); `#harness` é legado. E2 (slash commands) passa a ser opcional — prioridade menor que E1/E3/E4.

**Atualização 2026-12-10:** entrou o eixo **sensores** — skill `validacao-sensores` (documentação e ofícios) e entrega **E6** (avaliação piloto em app real). Ver § Sensores abaixo.

## Objetivo

Cobrir lacunas P1 e P2 da análise sem inflar contexto nem duplicar o ciclo harness em cada repo; **operacionalizar** orientação a ferramentas (segurança, arquitetura hexagonal, UI/UX, performance) com avaliação em projeto piloto. **Fora deste plano:** catálogo agent-skills, plugin Marketplace, `BUGBOT.md`, CI com harness-score (P3).

## Princípios de execução

1. **Um bloco por portão** — você valida o efeito observável (arquivos, hook, chat) antes do próximo bloco.
2. **GUIA.md** atualizado na mesma edição quando mudar pastas versionadas, commands ou hooks.
3. **`.gitignore` manual** — incluir `commands/` no Git ao versionar slash commands (hoje o bloco HARNESS MANUAL exclui).
4. **Rules:** a entrega 4 é a de maior risco; não misturar com hooks na mesma rodada.
5. **Sem `stop` rodando teste de produto** no meta-repo — só checagens locais do harness.

---

## Entregas revisáveis (ordem fixa)

| # | Nome | Lacunas | Risco | Estado |
|---|------|---------|-------|--------|
| E0 | Orientação sensores (docs) | Prioridades produto + anti-ruído | Baixo | **Concluído** (ver § Sensores) |
| E1 | Porta da frente | P2 README/AGENTS | Baixo | Pendente |
| E2 | Slash commands | P2 commands | Baixo | Pendente (opcional) |
| E3 | Hooks gate + feedback leve | P2/P1 enforcement local | Médio | Pendente |
| E4 | Rules enxutas e escopadas | P1 contexto | Alto | Pendente |
| E5 | Bootstrap `.cursor/` em projetos | P3 scaffold + validação-padrão | Baixo | Pendente |
| E6 | Avaliação piloto dos sensores | Provar IU + reviewer na prática | Médio | Pendente |

---

## Sensores — escopo no planejamento

### E0 concluído (não abre portão)

| Artefato | Caminho |
|----------|---------|
| Skill | `skills/validacao-sensores/SKILL.md` |
| Referências | `referencia-seguranca.md`, `referencia-arquitetura.md`, `referencia-ui-ux.md`, `referencia-performance.md` |
| Decisão | `skills/harness/docs/2026-12-09-decisao-skill-validacao-sensores.md` |
| Ofícios | `skills/harness/oficio/architect|tester|developer|reviewer.md` (seção sensores) |
| Templates | `templates/unidade-implementacao.md`, `templates/plano-testes.md` |
| GUIA | Menção à pasta `validacao-sensores` |

**Fluxo inalterado:** developer executa § Validação da IU; reviewer só eleva achado de ferramenta a ALTO nas quatro prioridades (segurança → arquitetura → UI/UX → performance).

### Ainda falta no plano (E1, E5, E6)

| Item | Entrega |
|------|---------|
| `README.md` / `AGENTS.md` apontam para `validacao-sensores` | E1 |
| Template `validacao-padrao.md` copiável para cada app (comandos placeholder + CI) | E5 |
| Piloto em **um** repositório de produto com IU real ou exercício | E6 |

### Matriz de avaliação (usada no E6 — critérios de sucesso)

Avaliação **qualitativa** no portão; não exige Sonar/Playwright instalados em todo app se o piloto escolher stack mínima.

| ID | Pergunta | Evidência | Passa se |
|----|----------|-----------|----------|
| S-01 | A IU lista só sensores do bloco? | § Validação da IU piloto | Sem “rode verify inteiro” genérico |
| S-02 | Comandos são one-shot e escopados? | Linhas copy-paste (`-Dtest=`, `--grep`, audit condicional) | Tempo de sensor &lt; 5 min no piloto (você ou agente cronometra ordem de grandeza) |
| S-03 | Segurança do REQ vira teste ou audit? | Plano de testes + RED/verde | 401/403 ou `audit-level=high` só se lockfile mudou |
| S-04 | ArchUnit só quando estrutura mudou? | IU + diff | Sem ArchUnit em bloco só de regra de negócio |
| S-05 | UI: Playwright/axe só com tela no bloco? | IU + rule 13 | E2E alinhado a “o que a pessoa experimenta” |
| S-06 | Performance só com NF no REQ? | REQ/IU | Nenhum sensor k6/Lighthouse sem número ou limite escrito |
| S-07 | Reviewer não bloqueia por ruído Sonar/lint? | Relatório de revisão simulado ou real | Médio/baixo estético → sugestão; ALTO só nas quatro prioridades |
| S-08 | Falso positivo documentado? | Nota em `estado.md` ou ADR piloto | Se houve, ajuste na IU ou na referência (uma linha) |

---

## E1 — Porta da frente do meta-repositório

### Critérios de aceite

- [ ] `README.md` na raiz de `~/.cursor` (~60–90 linhas): o que é o repo, o que versionar, link para `skills/harness/GUIA.md`, sincronizar outra máquina (`git clone` + paths).
- [ ] `AGENTS.md` na raiz (~80–120 linhas): mapa de pastas (`rules/`, `skills/harness/`, `skills/validacao-sensores/`, `skills/padroes-projeto/`, `agents/`, `hooks/`), limites (não gravar REQ de produto aqui), comando de verificação dos hooks, ponteiro “ciclo de produto → `.cursor/` do app”, “§ Validação → validacao-sensores”, “defaults da pessoa → padroes-projeto”.
- [ ] `GUIA.md` — seção **Git de ~/.cursor** lista `README.md`, `AGENTS.md`, `skills/validacao-sensores/` e futuros `commands/`.

### Arquivos

| Ação | Caminho |
|------|---------|
| Criar | `README.md` |
| Criar | `AGENTS.md` |
| Editar | `skills/harness/GUIA.md` |

### Validação (agente)

- Releitura: ambos &lt; 150 linhas; seções com headings; sem segredos.
- Links relativos para `skills/harness/GUIA.md` funcionam no GitHub/Editor.

### O que você testa no portão

Abrir `README.md` e `AGENTS.md` e confirmar que basta para outra máquina saber o que clonar e onde está o ciclo `#harness`.

---

## E2 — Slash commands

### Critérios de aceite

- [ ] Pasta `commands/` versionada (ajuste em `.gitignore` HARNESS MANUAL: `!commands/` `!commands/**` como em `hooks/`).
- [ ] Três commands com frontmatter `name` + `description`:

| Arquivo | Propósito |
|---------|-----------|
| `commands/harness.md` | Liga sessão: ler `SKILL.md`, `memoria/estado.md` do **projeto aberto** (não do meta-repo). |
| `commands/status.md` | Mostrar cartão a partir do `estado.md` do projeto aberto. |
| `commands/continuar.md` | Retomar etapa corrente sem repetir `#harness` (sessão já ligada). |

- [ ] `GUIA.md` e `AGENTS.md` mencionam `/harness` como atalho equivalente à primeira ativação.

### Validação

- Arquivos existem e corpo referencia `~/.cursor/skills/harness/SKILL.md`.
- `git check-ignore -v commands/harness.md` não deve ignorar após fix do `.gitignore`.

### Portão

No Agent, digitar `/` e ver os três commands; invocar `/harness` em workspace de **um app** (não só `~/.cursor`) e confirmar que o prompt orienta abrir o produto se necessário.

---

## E3 — Hooks (gate leitura + feedback de auditoria)

### Critérios de aceite

- [ ] `hooks/bloquear-leitura-sensivel.py` — evento `beforeReadFile`: negar paths que casem com `.env`, `.env.*`, `**/credentials*.json`, `**/*secret*`, `**/*.pem` (ajustável; lista documentada em comentário).
- [ ] `hooks/auditar-artefato.py` — evento `afterFileEdit`: se o arquivo editado estiver em `rules/*.mdc`, `hooks.json` ou `hooks/*.py`, rodar checagem leve (frontmatter YAML em `.mdc`, JSON válido, `py_compile` no `.py`); stderr com mensagem acionável para o agente; **não** formatar código de apps.
- [ ] `hooks.json` registra os três handlers: `beforeShellExecution` (existente), `beforeReadFile`, `afterFileEdit`.
- [ ] `AGENTS.md` — tabela de hooks e o que cada um enforce.

### Esboço `hooks.json` (alvo)

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      { "command": "python3 ./hooks/bloquear-destrutivo.py", "failClosed": true }
    ],
    "beforeReadFile": [
      { "command": "python3 ./hooks/bloquear-leitura-sensivel.py", "failClosed": true }
    ],
    "afterFileEdit": [
      { "command": "python3 ./hooks/auditar-artefato.py" }
    ]
  }
}
```

### Validação (agente)

```bash
python3 -m py_compile hooks/bloquear-destrutivo.py hooks/bloquear-leitura-sensivel.py hooks/auditar-artefato.py
python3 -c "import json; json.load(open('hooks.json'))"
```

Testes manuais sugeridos no portão (você ou agente com permissão): simular leitura de `.env` negada; editar uma `.mdc` inválida e ver stderr.

### Explicitamente não neste bloco

- Hook `stop` com `mvn test` / `npm test` (só faz sentido no repo do app; documentar em `AGENTS.md` como recomendação por projeto).
- `beforeMCPExecution` (política MCP varia por máquina).

---

## E4 — Refatoração de rules (carga de contexto)

### Meta

Passar de **15× `alwaysApply: true`** para **≤4 always-on curtas** + demais por `globs` ou `alwaysApply: false` com `description` forte.

### Always-on após refatoração (alvo)

| Arquivo | Conteúdo |
|---------|----------|
| `00-conversa.mdc` | PT-BR; três camadas em 5 linhas; formato do cartão; remissão de portões/formulário para `skills/harness/SKILL.md` (remover duplicação longa). |
| `01-gatilhos-harness.mdc` | Só gatilho `#harness`, sessão ligada, orquestrador local; ~15 linhas. |
| `07-git-fora-do-ciclo.mdc` | Inalterado em espírito; manter curto. |
| *(opcional)* `15-lembrete-skills-harness.mdc` | 8 linhas: “políticas de entrega estão em skills/ofícios; com sessão harness ler SKILL.md”. **Só se** após teste ainda faltar recall — preferência é **não** criar e confiar em 01 + skill. |

### Tabela de migração (rules 02–14)

| Rule | `alwaysApply` | `globs` / gatilho |
|------|---------------|-------------------|
| 02-testes-unidade | `false` | `description`: tester harness, testes no projeto |
| 03-codigo-real | `false` | `description`: developer harness, código de produção |
| 04-layout-tela | `false` | `globs`: `**/*.{tsx,jsx,vue,svelte,css,scss}` + `**/*.dart` |
| 05-tema-front-mobile | `false` | mesmos globs UI |
| 06-fechar-servidores | `false` | `description`: portão harness, encerrar processos do ciclo |
| 08-docs-decisoes-tecnicas | `false` | `globs`: `**/.cursor/decisoes/**` |
| 09-ui-produto-final | `false` | globs UI + `**/app/**`, `**/screens/**` |
| 10-readme-colocar-no-ar | `false` | `globs`: `README.md`, `**/README.md` |
| 11-integracao-dev-fake-prod-real | `false` | `description`: integração externa OAuth/email/pagamento |
| 12-testes-isolados-sem-residuos | `false` | `globs`: `**/*test*`, `**/src/test/**`, `**/__tests__/**` |
| 13-entrega-vertical-backend-front | `false` | `description`: sessão harness com front no escopo |
| 14-banco-esquema-unico | `false` | `globs`: `**/*.sql`, `**/db/migration/**`, `**/flyway/**` |

Cada rule migrada: revisar `description` ≥ 40 caracteres estilo “Use quando…”.

### Ofícios / SKILL

- Conferir que `oficio/tester.md`, `developer.md`, `reviewer.md` citam as rules relevantes (uma linha cada) para compensar perda de always-on.
- **Não** duplicar corpo de rule dentro de `SKILL.md`.

### Validação

- Contagem: `rg -l 'alwaysApply: true' rules/` → ≤4 arquivos.
- Chat **sem** `#harness` em projeto qualquer: você avalia se respostas ficaram menos “processo harness”.
- Chat **com** `#harness`: ciclo ainda respeita portões (teste rápido em app seu).

### Rollback

Branch git ou restore dos 15 `.mdc` anteriores se recall de políticas cair em revisão real.

---

## E5 — Bootstrap de projeto

### Critérios de aceite

- [ ] `skills/harness/templates/bootstrap/.cursor/` com árvore mínima:
  - `context/projeto.md` (placeholder)
  - `memoria/estado.md` (cópia enxuta do template)
  - `requisitos/.gitkeep`
  - `tecnico/.gitkeep`
  - `decisoes/.gitkeep`
- [ ] `skills/harness/workflows/01-descobrir-requisitos.md` ou `GUIA.md` — uma linha apontando “copiar `templates/bootstrap/.cursor` na primeira IU”.
- [ ] `skills/harness/templates/validacao-padrao.md` — modelo por app: tabela segurança/arquitetura/UI/perf com comandos placeholder e o que fica só na CI.
- [ ] Bootstrap inclui cópia ou link: `.cursor/tecnico/validacao-padrao.md` (a partir do template).
- [ ] Nota no template de README do app (ou `validacao-padrao.md`): sensores do dia a dia vêm da IU; catálogo global em `~/.cursor/skills/validacao-sensores/`.

### Validação

Copiar bootstrap para pasta temporária e verificar estrutura.

---

## E6 — Avaliação piloto dos sensores

Executar **depois de E5** (bootstrap + `validacao-padrao.md`) ou em paralelo se o app piloto **já** tiver `.cursor/` — precisa de repositório de produto aberto, não só `~/.cursor`.

### Pré-requisitos

- Você indica **um** repo piloto (stack Java, Node ou outro).
- E0 concluído; architect usa `validacao-sensores` ao redigir a IU piloto.

### Critérios de aceite

- [ ] IU piloto (ou bloco em IU existente) com § Validação preenchida via skill — mínimo: unit + um sensor entre segurança, ArchUnit, Playwright/axe (se houver tela), performance **só se** houver NF no REQ.
- [ ] `.cursor/tecnico/validacao-padrao.md` no piloto preenchido com comandos reais do README/manifesto do app.
- [ ] Developer rodou linhas da IU; handoff com PASS ou erro corrigido (caminho curto ou trecho de ciclo).
- [ ] Reviewer (ou simulação no chat) aplica matriz S-01–S-08; relatório com veredito e nota se houve falso positivo evitado ou não.
- [ ] Ajuste pós-piloto: no máximo **uma** edição em referência da skill ou no template `validacao-padrao.md` se S-08 falhar — não reescrever catálogo inteiro.

### Portão humano

Você lê a § Validação da IU piloto e confirma: comandos são claros, escopo parece justo, e a matriz S-01–S-07 passou. Se S-08 apontou ruído, confirma o ajuste documentado.

### Fora do E6

- Instalar Sonar/Playwright no piloto se ainda não existirem — pode ser IU anterior de infra; E6 pode usar só unit + lint + um teste de auth se for o que o app tem.

---

## Sequência de execução (agente)

```mermaid
flowchart LR
  E0[E0 sensores docs] --> E1
  E1[E1 README AGENTS] --> E2[E2 commands]
  E2 --> E3[E3 hooks]
  E3 --> E4[E4 rules]
  E4 --> E5[E5 bootstrap]
  E5 --> E6[E6 piloto sensores]
```

`E0` já concluído; execução restante começa em **E1**.

Entre blocos: atualizar `skills/harness/memoria/estado.md`, cartão `AGUARDANDO_TESTE`, sugestão de commit, **parar** até você dizer Seguir.

---

## Comandos de validação globais (cada entrega)

```bash
cd ~/.cursor
python3 -m py_compile hooks/*.py
python3 -c "import json; json.load(open('hooks.json'))"
# Opcional se instalado: harness-score scan . --scope user
```

---

## Riscos e mitigação

| Risco | Mitigação |
|-------|-----------|
| Agente fora do harness ignora políticas 02–13 | Ofícios + skill harness; globs cobrem UI/SQL/README |
| Hook bloqueia leitura legítima de `.env.example` | Allowlist `*.example`, `*.sample`, `README` |
| `afterFileEdit` barulho | Só paths sob `~/.cursor/rules`, `hooks` |
| Commands ignorados pelo Git | Editar bloco HARNESS MANUAL |

---

## Documentação de decisão

Ao concluir E4, criar `skills/harness/docs/2026-12-XX-decisao-rules-scoped.md` (decisão técnica: always-on vs globs) — skill `docs-decisoes-tecnicas`, público arquiteto.

---

## Estimativa de esforço (agente)

| Entrega | Turnos agente (ordem de grandeza) |
|---------|-------------------------------------|
| E1 | 1 |
| E2 | 1 |
| E3 | 1–2 |
| E4 | 2–3 |
| E5 | 1 |
| E6 | 2–3 (exige repo piloto + portão) |
| E0 | — (feito) |
| **Total** | **8–11** turnos com portões (sem E2 opcional: **7–10**) |

---

## Status do plano

| Campo | Valor |
|-------|--------|
| Aprovado por você | pendente |
| Próxima ação após OK | Executar **E1** neste chat |