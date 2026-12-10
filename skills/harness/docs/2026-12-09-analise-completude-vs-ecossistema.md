# Análise de completude do harness (~/.cursor) frente ao ecossistema

Documentação **somente para pessoas** (como o `GUIA.md`). Não altera rules, skills, hooks nem projetos. Data da pesquisa: 2026-12-09.

## Objetivo e método

Comparar o harness global em `~/.cursor` e o modelo por projeto que ele impõe com conjuntos de artefatos que a comunidade e referências oficiais tratam como “harness completo” para agentes de código no Cursor e em ferramentas compatíveis (Claude Code, Copilot, etc.).

**Fontes principais:**

| Fonte | O que traz |
|-------|------------|
| [Harness Score — Cursor harness surface](https://github.com/paladini/harness-score/blob/main/docs/guide/cursor-harness-surface.md) | Mapa de artefatos Cursor (rules, skills, commands, hooks, MCP, subagents) e quando usar cada mecanismo |
| [Harness Score — métricas L0–L4](https://github.com/paladini/harness-score/blob/main/docs/guide/metrics-and-codes.md) | 36 checagens em 6 dimensões (contexto, skills, hooks, sensores, CI, higiene) |
| [AI-Native Software Engineering — harness](https://ainativesoftware.engineering/harness) | Convenção `AGENTS.md`, limites em três níveis, maldição das instruções |
| [AI Agent Guidebook — harness engineering](https://github.com/ai-curriculum-project/ai-agent-guidebook/blob/main/best-practices/harness-engineering.md) | Loop de steering: erro repetido → corrigir harness, não o prompt |
| [Addy Osmani — agent-skills + Cursor](https://github.com/addyosmani/agent-skills/blob/main/docs/cursor-setup.md) | Layout mínimo: rules finas + skills on-demand; evitar muitas rules always-on |
| [Cursor changelog 1.6–1.7](https://cursor.com/changelog) | Commands (`.cursor/commands/`), Hooks beta |
| Documentação agregada ([cursor-handbook](https://github.com/girijashankarj/cursor-handbook)) | `BUGBOT.md`, frontmatter de agents/commands, eventos de hooks |

**Escopo desta análise:** repositório `~/.cursor` (harness **global da máquina**) mais o **contrato** que o harness exige em cada projeto (`.cursor/context`, `memoria`, `requisitos`, etc.). Não foi avaliado nenhum repositório de produto específico.

---

## Modelo em dois andares (diferencial próprio)

A maioria dos guias assume **um repositório = um harness versionado** (`AGENTS.md` na raiz, `.cursor/` no git do app). Este setup **deliberadamente separa**:

| Andar | Onde | Função |
|-------|------|--------|
| **Global** | `~/.cursor/rules`, `skills`, `agents`, `hooks` | Processo de entrega, papéis, portões, políticas transversais (PT-BR, TDD, UI, integrações dev/prod) |
| **Por projeto** | `.cursor/` dentro do app | Produto, IU, REQ, estado da sessão, decisões técnicas, rules/skills locais |

Isso é **mais rico** que um `AGENTS.md` genérico para quem desenvolve vários apps com o mesmo ciclo — mas **não substitui** o que cada repo ainda precisa ter (comandos de build/test, mapa do código, CI). O `GUIA.md` já documenta essa divisão; o ecossistema externo raramente descreve esse padrão “harness global + memória no projeto”.

---

## Inventário atual (global)

### Presente e versionado (segundo `GUIA.md` / `.gitignore`)

| Artefato | Estado | Observação |
|----------|--------|------------|
| **Rules** | 15 arquivos `.mdc` em `rules/` | Todos com `alwaysApply: true`; **nenhum** usa `globs` |
| **Skill harness** | `skills/harness/` — SKILL, 7 workflows, 5 ofícios, 12 templates | Orquestração multi-papel bem acima da média de “um skill de TDD” |
| **Skills satélite** | `integracao-dev-fake-prod-real`, `ui-produto-final`, `docs-decisoes-tecnicas`, `escrita` | Procedimentos on-demand alinhados às rules homônimas |
| **Subagents** | 5 em `agents/` (architect, designer, developer, tester, reviewer) | `name`, `description`, `model`; corpo aponta para ofício + workflow |
| **Hooks** | `hooks.json` + `hooks/bloquear-destrutivo.py` | Só `beforeShellExecution` (gate); `failClosed: true` |
| **Guia humano** | `GUIA.md` | Agentes não leem em runtime (bom para disclosure progressivo) |

### Ausente ou fora do git (global)

| Artefato | Estado |
|----------|--------|
| **`AGENTS.md`** na raiz de `~/.cursor` | Ausente |
| **`README.md`** na raiz de `~/.cursor` | Ausente |
| **`.cursor/commands/`** | Pasta não existe (e está na lista de exclusão do git no guia) |
| **Hooks de feedback** | Sem `afterFileEdit`, `stop`, `postToolUse`, etc. |
| **`mcp.json` versionado** | Não faz parte do conjunto versionado descrito no guia |
| **`BUGBOT.md`** | Ausente |
| **Plugin / marketplace** | Não empacotado como `.cursor-plugin` |
| **Subagent “orquestrador”** | O chat pai orquestra; só há os cinco papéis de execução |

### Contrato por projeto (exigido pelo harness, não no `~/.cursor`)

| Caminho | Papel frente ao ecossistema |
|---------|------------------------------|
| `.cursor/context/projeto.md` | Substitui parte do “o que é este projeto” de um `AGENTS.md` |
| `.cursor/memoria/estado.md` | Memória de sessão — **não** aparece em harnesses genéricos; é extensão forte |
| `.cursor/requisitos/`, `.cursor/tecnico/` | REQ, IU, planos, handoffs, revisão — mais formal que a maioria dos repos |
| `.cursor/decisoes/` | ADRs datados — alinhado a boas práticas de “linkar detalhe fora do mapa” |
| `.cursor/rules/`, `.cursor/skills/` locais | Equivalente a rules/skills **scoped** por stack ou produto |
| `README.md` na raiz do app | Rule `10-readme-colocar-no-ar` — cobre CTX-07 **no produto**, não no meta-repo |
| `.cursor/workflows/00-orquestrador-harness.md` | Override opcional (ex.: sharechar) |

---

## Matriz: superfície Cursor vs este harness

Legenda: ✅ forte / adequado · ⚠️ parcial ou desalinhado com boas práticas · ❌ ausente (no nível global) · ➖ intencionalmente em outro lugar (projeto)

| Mecanismo (Harness Score / Cursor) | Ecossistema “completo” | Este harness |
|-----------------------------------|------------------------|--------------|
| Arquivo de contexto always-on (`AGENTS.md`) | Mapa &lt;150 linhas: build, test, limites | ➖ `projeto.md` + README do app; ❌ sem mapa do meta-repo `~/.cursor` |
| Rules com ativação mista | Poucas `alwaysApply`; resto `globs` / relevância | ⚠️ 15/15 always-on → **carga fixa alta** em todo chat |
| Skills procedimentais | Vários skills curtos + `description` gatilho | ✅ harness + satélites; corpos longos nos workflows (lugar certo) |
| Commands (`/nome`) | Workflows disparados pela pessoa | ❌ global |
| Subagents | ≥1 com frontmatter; tarefas delegáveis | ✅ cinco papéis; falta documentar delegação do pai explicitamente em um agent file (opcional) |
| Hooks gate | Bloqueio shell/MCP/read/tool | ⚠️ só shell destrutivo |
| Hooks feedback | format pós-edit, verificação no `stop` | ❌ |
| MCP versionado | Ferramentas com higiene de segredo | ➖ por projeto/sessão |
| Sensores (test, lint, types) | Config no repo do app | ➖ projeto; harness **referencia** comando na IU |
| CI / pre-commit | Pipeline que roda sensores | ➖ projeto |
| Higiene (.gitignore, lockfile, secrets) | Repo do app | ⚠️ `~/.cursor` tem `.gitignore` manual; sem README nem LICENSE públicos na análise |
| Plugin reutilizável | Distribuir harness entre times | ❌ |

---

## Onde este harness já supera o “kit padrão”

1. **Máquina de estados e portões** — Status (`RED`, `AGUARDANDO_TESTE`, `VALIDADO`, …), cartão de quatro linhas, formulário no portão, Git fora do ciclo: não há equivalente em [agent-skills](https://github.com/addyosmani/agent-skills) ou em setups mínimos de rules + TDD skill.

2. **Separação rule (política) vs skill (procedimento) vs ofício (papel)** — Alinhado à recomendação oficial rules/skills; vai além com workflows numerados e templates de artefatos (REQ, IU, plano de testes, contrato UI, commit sugerido).

3. **Entrega vertical e qualidade** — Rules 12–14 (testes isolados, backend+front no mesmo bloco, schema único) cobrem falhas comuns que guias genéricos não tratam.

4. **Subagents reais** — Muitos projetos só têm skills; aqui há cinco delegados com modelo e instrução mínima no corpo (contexto injetado pelo pai).

5. **Hook com enforcement** — Já há pelo menos um gate materializado (não só prosa “nunca faça force push”).

6. **Loop de manutenção** — `SKILL.md` e `GUIA.md` exigem controle novo só após falha real + pergunta rule/skill; ecoa o [steering loop](https://github.com/ai-curriculum-project/ai-agent-guidebook/blob/main/best-practices/harness-engineering.md).

7. **Memória durável no projeto** — `estado.md` permite retomar IU sem depender do histórico do chat — ponto fraco na maioria dos harnesses “só AGENTS.md”.

---

## Lacunas e riscos (priorizados)

### P1 — Carga de contexto (rules)

**Sintoma:** As 15 rules globais usam `alwaysApply: true`, incluindo `00-conversa` (texto longo com fluxo de portão) e várias políticas que só importam durante `#harness` ou ao editar certos tipos de arquivo.

**Referência:** Harness Score CTX-05 (“nem toda rule é blanket always-on”); artigo da maldição das instruções (probabilidade de seguir *todas* cai exponencialmente); [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/docs/cursor-setup.md) recomenda 1–2 rules finas always-on + skills.

**Risco:** Em chats **fora** do harness, o agente ainda carrega políticas de tester, IU, README de subida, etc.

**Direção futura (não implementada):** Enxugar always-on para gatilho + conversa mínima; mover políticas de domínio (banco, integração, UI) para `globs` ou skills; duplicata entre `00-conversa` e `SKILL.md`/`01-gatilhos` merece auditoria de uma única fonte.

### P1 — Sensores automáticos vs confiança no modelo

**Sintoma:** Validação depende do developer rodar o comando da IU e do reviewer confiar no registro; não há hook `stop` que execute o teste nem `afterFileEdit` com formatter.

**Referência:** Guidebook — violação barata → linter; “agent parou antes do verde” → hook `Stop`; Harness Score L3/L4 exige hooks de feedback e CI.

**Risco:** Comando não rodado fica `NAO_EXECUTADO` na revisão, mas isso é **processo**, não **enforcement** do runtime Cursor.

### P2 — Sem “porta da frente” no meta-repositório

**Sintoma:** Não há `README.md` nem `AGENTS.md` em `~/.cursor` explicando layout, o que versionar e como sincronizar outra máquina.

**Referência:** CTX-01/07; prática “instruction file é mapa, não enciclopédia”.

**Nota:** `GUIA.md` cumpre parte disso para humanos, mas agentes abrindo o workspace `~/.cursor` não têm mapa curto always-on dedicado.

### P2 — Commands de atalho

**Sintoma:** Não existem `/harness`, `/status`, `/revisar` em `.cursor/commands/`.

**Referência:** Cursor 1.6+; Harness Score SKL-03.

**Benefício potencial:** Disparo explícito pelo humano sem depender de lembrar `#harness` na primeira mensagem (complementa, não substitui, a sessão ligada).

### P2 — Cobertura de hooks

**Sintoma:** Apenas `beforeShellExecution` para comandos destrutivos.

**Ausências comuns em harnesses maduros:**

| Evento | Uso típico |
|--------|------------|
| `beforeReadFile` | Bloquear `.env`, credenciais |
| `beforeMCPExecution` | Restringir MCPs perigosos |
| `afterFileEdit` | Formatter/linter rápido |
| `stop` | Rodar teste ou script de verificação antes de encerrar turno |
| `sessionStart` | Injetar ponteiro para `estado.md` do projeto aberto (se existir) |

**Referência:** Harness Score HKS-03 (gate) e HKS-04 (feedback).

### P3 — Kit “agent-skills” horizontal

**Sintoma:** Não há skills genéricos tipo debugging, performance, security hardening, CI/CD do catálogo [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills).

**Avaliação:** Para quem já tem ciclo fechado architect→tester→developer, isso pode ser **desejável só como biblioteca opcional**, não como falta do núcleo. Útil em caminho curto ou conversas sem harness.

### P3 — BUGBOT, plugin, métricas

**Sintoma:** Sem `BUGBOT.md`, sem empacotamento plugin, sem integração com [harness-score](https://github.com/paladini/harness-score) para medir evolução L0–L4.

**Avaliação:** Opcional para uso solo; útil se o harness for compartilhado ou auditado em CI.

### P3 — Checklist por novo projeto

**Sintoma:** O harness impõe `context/projeto.md` e estrutura sob demanda, mas não há template único versionado em `~/.cursor` (scaffold) além dos templates de documentos dentro de `skills/harness/templates/`.

**Avaliação:** Um “bootstrap de `.cursor/`” reduziria esquecimento de pastas iniciais.

---

## Estimativa qualitativa vs Harness Score

O scanner [Harness Score](https://github.com/paladini/harness-score) mede sobretudo **repositórios de aplicação**. Aplicado ingenuamente só a `~/.cursor`:

| Dimensão | Leitura qualitativa |
|----------|---------------------|
| **Context** | Parcial: rules e guia humano fortes; falta `AGENTS.md`/README na raiz; rules sem escopo por glob |
| **Skills & commands** | Bom em skills; fraco em commands |
| **Hooks** | Gate básico; sem feedback → abaixo de L4 |
| **Sensors & CI** | N/A no meta-repo (esperado) |
| **Hygiene** | Parcial (gitignore documentado no guia; sem LICENSE analisado aqui) |

No **projeto de produto** bem mantido (README com comandos, testes, CI, `.cursor/context` + estado), o **efetivo** para o agente pode chegar a L2–L3 mesmo com harness global assimétrico — desde que o app cubra sensores e CI.

---

## Síntese executiva

| Pergunta | Resposta curta |
|----------|----------------|
| O harness está “incompleto”? | Para **processo de entrega multi-papel**, está **acima** da média do ecossistema. Para **superfície Cursor canônica** (AGENTS, commands, hooks ricos, rules scoped), há **lacunas claras**. |
| O que mais falta para “completo” no sentido Cursor/Harness Score? | (1) Reduzir e escopar rules always-on; (2) hooks de feedback e opcionalmente `stop` com verificação; (3) mapa curto do meta-repo; (4) commands opcionais; (5) por app: README/AGENTS com comandos exatos + CI. |
| O que não falta (e não deve ser copiado cegamente)? | Duplicar todo o processo harness dentro de cada repo; colar dezenas de skills genéricos always-on; substituir portões humanos por automação total sem aceite de produto. |

---

## Próximos passos sugeridos (quando for hora de mudar)

Ordem conservadora, alinhada ao próprio harness (“só após falha real”):

1. Medir **falhas reais** fora do ciclo (rules ignoradas, comando não rodado, contexto estourado).
2. Escolher **uma** melhoria P1 com maior custo/benefício (tipicamente: refatorar always-on *ou* hook `stop` piloto no projeto alvo).
3. Rodar **harness-score** no repo de um app representativo com `--scope user` para ver score **effective** vs **maturity**.
4. Só então: commands, scaffold de projeto, plugin — se houver necessidade de compartilhar com outra máquina ou time.

---

## Referências rápidas (URLs)

- https://github.com/paladini/harness-score/blob/main/docs/guide/cursor-harness-surface.md  
- https://github.com/paladini/harness-score/blob/main/docs/guide/metrics-and-codes.md  
- https://ainativesoftware.engineering/harness  
- https://github.com/ai-curriculum-project/ai-agent-guidebook/blob/main/best-practices/harness-engineering.md  
- https://github.com/addyosmani/agent-skills/blob/main/docs/cursor-setup.md  
- https://cursor.com/changelog (Commands 1.6, Hooks 1.7)