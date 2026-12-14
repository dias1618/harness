# Referência — decisões técnicas padrão

Documento **extensível**: a pessoa pode acrescentar itens no fim (§ Acréscimos). Agentes seguem o que estiver escrito aqui enquanto não houver contraditório aprovado no REQ.

---

## 0. Simplificação (válvula de escape)

Padrão completo **não** é obrigatório em todo bloco. O architect declara na IU ou no ADR **uma linha** qual nível se aplica.

| Nível | Quando | O que pode enxugar |
|-------|--------|---------------------|
| **Completo** | Regra de negócio não trivial, segurança, integração, vários agregados | Domínio rico, mapper manual nas bordas, ArchUnit se estrutura mudou |
| **Padrão** | CRUD com invariantes simples | DomainService só se cruzar agregado; projeção SQL para lista |
| **Mínimo** | Referência estática, flag, config interna sem RN sensível | Use case fino + validação na borda; **sem** DomainService; entity próxima do domínio **só** neste bloco, com ADR |

Sinais para **não** usar mínimo: auditoria sensível, dinheiro, permissão por papel, estado com máquina de transição, dado pessoal.

Pular camada (ex.: menos mapper, menos VO) **exige** ADR de uma linha: o que foi simplificado e por que o risco é baixo.

---

## 1. Banco de dados

### Modelo e schema

- **Um** modelo de banco por aplicação (instância), tabelas no schema padrão (`public`) ou em **um único** schema nomeado — alinhado à rule `14-banco-esquema-unico`.
- **Não** criar schema PostgreSQL por módulo/bounded context.
- **Chave primária:** preferir **UUID** (ou ULID) em APIs públicas e integrações; serial/bigserial aceitável em tabela puramente interna — fixar no REQ do contexto.
- **Exclusão:** definir por contexto **soft delete** (`st_*` / flag) vs hard delete; cadastros básicos equivalentes usam o **mesmo** critério no app.

### Leitura: projeção no mesmo banco vs CQRS com réplica

| Abordagem | Quando usar | Nota 3FN |
|-----------|-------------|----------|
| **Query + DTO / JOIN na aplicação** | Listas pequenas, poucos JOINs | Mantém 3FN nas tabelas de escrita |
| **View ou projeção desnormalizada no mesmo PostgreSQL** | Listagem/dashboard com muitos JOINs repetidos; relatório no app | Conta como exceção à 3FN — **ADR** com ganho (performance ou clareza SQL) |
| **Banco ou réplica de leitura separado** | Volume alto, isolamento de carga, pipelines de projeção assíncrona | CQRS de verdade; não usar “só porque” |

Ordem de preferência: query/DTO → view no mesmo banco → réplica/leitura CQRS.

### Normalização

- Projetar até a **3ª forma normal (3FN)** nas tabelas de **escrita**.
- Violar 3FN só com **ganho grande** de desempenho ou de organização, registrado no ADR da entrega (views de leitura entram aqui).
- **Evitar** extremos inúteis: tabela de uma coluna só, decomposição que não traz clareza nem performance.

### Prefixos de coluna (padrão)

| Prefixo | Significado | Exemplo |
|---------|-------------|---------|
| `tp_` | Tipo discriminado (inteiro 1..N, domínio fechado) | `tp_pessoa` |
| `st_` | Situação / máquina de estados (inteiro) | `st_pedido` |
| `txt_` | Texto livre ou descritivo longo | `txt_observacao` |
| `nm_` | Nome / rótulo | `nm_cliente` |
| `dt_` | Data ou data-hora (API em ISO-8601; TZ documentada no README) | `dt_cadastro` |

Estender com o mesmo estilo (`id_`, `nr_`, `vl_` com tipo monetário adequado). O REQ pode fechar a lista por contexto.

**Integridade:** para `tp_` e `st_`, usar **CHECK** constraint ou tabela de domínio referenciada — evitar inteiro solto sem limite no banco.

### Usuários PostgreSQL (padrão em todo ambiente)

| Usuário | Papel |
|---------|--------|
| **Administrador** | Nome **não padrão**; DDL e manutenção; **migrações Flyway/Liquibase** em CI e deploy rodam com este usuário |
| **Aplicação** | **Só DML** nas tabelas do app; datasource do runtime |
| **Consulta** | **Somente SELECT**; relatórios ou ferramentas analíticas |

Documentar no README: roles, grants, qual processo usa qual usuário. A aplicação **nunca** executa DDL em produção.

---

## 2. Domínio e persistência

- **Domínio rico:** invariantes e regras nos **modelos**, com **VOs** e **enums** em vez de primitivos quando o conceito existir.
- **Entity de persistência:** reflexo das **tabelas**; colunas com prefixos.
- **Modelo de domínio** pode **diferir** da tabela.
- **Mappers:**
  - **Manual obrigatório** em domínio ↔ persistência e onde houver invariante ou dinheiro.
  - DTO espelho **sem regra** (só transporte): pode usar record/classe imutável e mapeamento trivial inline; **evitar** MapStruct/geradores nas bordas de domínio. Gerador só com ADR para lote grande de DTO anêmico.
- **Use case:** **orquestração** apenas; **transação** delimita um caso de uso salvo ADR para fluxo longo.
- **Regra de negócio:** no domínio; **DomainService** quando precisar de repositório/gateway ou **mais de um** agregado — não como lixo de regra que cabia no agregado.
- **Use case sem interface** obrigatória.
- **Gateway:** externo; **Repository:** banco interno.

---

## 3. Observabilidade

- Infraestrutura: HTTP, pool, fila, runtime.
- Negócio: eventos **agregados** (contador, log estruturado sem PII) — ex.: pedido confirmado, pagamento recusado, acesso negado.
- **Cardinalidade:** métricas com labels de baixa cardinalidade (status, tipo de erro). **Não** usar id de usuário/pedido como label de série Prometheus.
- Request id correlacionado front ↔ back quando houver API.

---

## 4. Segurança (web e API)

- Cabeçalhos de segurança (CSP, HSTS em prod, X-Frame-Options, etc.) conforme stack.
- Validação na **borda**; invariantes no domínio.
- **Upload:** MIME, extensão, tamanho, scan quando couber.
- SQL parametrizado; sem concatenação de comando.
- Alinhar à skill `integracao-dev-fake-prod-real` em `dev`.
- **PATCH/PUT:** campos permitidos em whitelist; auditoria e versão **ignoradas** se enviadas pelo client.

---

## 5. Contrato front ↔ back

- Payload **mínimo**.
- Front **não envia** `createdAt`, `createdBy`, versão otimista, etc. — o back cria via factory/construtor.
- Back expõe **id + rótulo** em listas de seleção; endpoint dedicado se o GET completo expõe sensível ou grafo grande.
- Reaproveitar GET só com poucos campos extras e sem dado sensível; senão endpoint de pesquisa.
- **Paginação e ordenação:** padrão único documentado no README da API (ex.: `page`, `size`, `sort`).

---

## 6. UI e UX (complementa designer, `ui-produto-final` e `filosofia-ux-visual`)

- Filosofia detalhada (fluxo, shell 840px, estados, tema completo, anti-padrões): `~/.cursor/skills/filosofia-ux-visual/SKILL.md`; checklist de revisão: `~/.cursor/guards/ux-produto.md`.
- **Função núcleo na frente** — home de negócio após onboarding/login; satélites no menu.
- **Uma ação primária** por rota; sessão em andamento visível na nav quando o domínio tiver.
- **Responsivo** até largura de celular; componentes do **mesmo design system** em todos os breakpoints.
- **Shell por superfície** (não copiar layout web no mobile):
  - **Web (tablet/desktop):** navegação primária em **menu lateral** (colapsável ou fixa); conteúdo de lista **centralizado** (~560–640px).
  - **Mobile (largura estreita):** **drawer** acessível por ícone **ou** barra inferior com destinos principais — mesma árvore de rotas, **ergonomia de toque**, não sidebar fixa espremida; telas filhas só com voltar.
- Visual **minimalista**; até **três cores de marca** + neutros + cores **semânticas** de feedback (sucesso/erro/aviso), documentadas no contrato visual; tema cobre cards/inputs/chips, não só a barra superior.
- Telas **finais** desde o início; onboarding em tela cheia sem nav quando houver primeira visita.
- Cadastros “básicos” equivalentes: mesmo fluxo salvar, voltar, excluir com confirmação, vazio com `EmptyState` + CTA quando couber.
- **Componentes compartilhados:** `EmptyState`, barra de ação fixa, cards de lista, seções de configuração — documentados no contrato ou design system local.

---

## 7. Monorepo e ambientes

- **Monorepo:** back, front, mobile e demais serviços no mesmo repositório.
- **CI:** pipelines filtradas por caminho quando o repo for grande (só módulo alterado).
- **README** na raiz + **README por parte** (rule `10-readme-colocar-no-ar`).
- **`.env.example`**; sem segredos no código.
- **dev**, **homologação**, **produção** com configs distintas; homolog espelha prod em integrações quando possível.

---

## 8. Revisão — severidade (`padroes-projeto`)

O reviewer usa esta tabela; não inventar ALTO fora dela.

| Severidade | Exemplos no diff do bloco |
|------------|---------------------------|
| **ALTO** | App runtime com DDL; front envia auditoria em write; schema PostgreSQL extra sem ADR; regra de negócio crítica só no use case; upload sem validação; violação clara de auth do REQ; usuário app com grant DDL |
| **Médio** | Prefixo de coluna omitido em campo novo; quarto “cor de marca” fora do contrato; tema só na AppBar com telas novas em default do framework; vazio sem copy de produto; MapStruct na borda de domínio sem ADR; GET reutilizado expondo campo sensível |
| **ALTO (UX)** | Hub/rota de engenharia; sidebar fixa em largura de telefone; fluxo do bloco inutilizável; função núcleo substituída por hub de atalhos; ação primária inacessível — ver `guards/ux-produto.md` |
| **Baixo / sugestão** | Nome de variável; débito fora do escopo; preferência estética sem contrato |

---

## Acréscimos (pessoa)

_Itens adicionados depois entram aqui, com data opcional._

### 2026-12-10 — Refinamentos pós-crítica

- §0 simplificação; §1 leitura view vs CQRS; §6 shell mobile; §8 severidade revisão; mappers e observabilidade ajustados.

### 2026-12-13 — Filosofia UX/visual (Lista Mercado → global)

- Skill `filosofia-ux-visual`; rules `20`–`21`; guard `guards/ux-produto.md`; §6 e §8 alinhados.