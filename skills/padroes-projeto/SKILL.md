---
name: padroes-projeto
description: Padrões técnicos e de produto da pessoa para novos monorepos — banco (schema único, prefixos, 3FN, usuários PG), domínio rico, use cases, gateways, API mínima, segurança, observabilidade, UI responsiva e componentes, monorepo e ambientes. Use ao modelar REQ/IU/ADR, persistência, telas, integrações ou revisar diff que toque dados, API ou UX. Filosofia de fluxo e visual: skill filosofia-ux-visual.
---

# Padrões de projeto (global)

Decisões **padrão** em todo monorepo novo, salvo a pessoa contradizer na conversa ou no REQ. Complementam rules `04`–`11`, `13`–`14`, `20`–`21` e skills `ui-produto-final`, `filosofia-ux-visual`, `validacao-sensores`. Detalhe: [referencia-decisoes.md](referencia-decisoes.md). A pessoa pode ampliar essa referência depois.

## Quando ler

| Papel | Momento |
|-------|---------|
| **Architect** | REQ, IU, ADR, modelagem de dados e API |
| **Developer** | Persistência, domínio, use case, adaptador, endpoint, front |
| **Designer** | Contrato visual, shell, componentes, consistência entre telas |
| **Reviewer** | ALTO se violar padrão explícito abaixo no escopo da IU |
| **Tester** | Testes de domínio, auth, contrato mínimo de API |

## Resumo executivo

- **Simplificação:** níveis completo / padrão / mínimo na IU; ADR de uma linha se enxugar camadas (§0).
- **Banco:** schema único; leitura por DTO → **view no mesmo banco** → réplica CQRS, nesta ordem; 3FN na escrita; prefixos com CHECK; usuários admin (DDL/migração), app DML, consulta SELECT.
- **Domínio:** rico; entity ≠ agregado; validação de campos/invariantes na entidade, comando ou `domain.validacao` (rule `18-dominio-rico-validacao`); **mapper manual nas bordas que importam**; DTO trivial sem gerador nas bordas de domínio; sem setters em tipos de `domain`.
- **Aplicação:** **um use case por ação do usuário**, classe nomeada pela ação, método público único **`execute`** (rule global `19-use-case-uma-acao-execute`); orquestra e transação por caso de uso; DomainService só quando necessário; **injeta a porta que usa** (sem `instanceof` — rule `16-portas-injecao-direta`). Sem fachada CRUD multi-método.
- **Ops:** métricas de negócio sem alta cardinalidade nos labels.
- **API:** payload mínimo; paginação padrão; whitelist em PATCH.
- **UI:** web menu lateral; **mobile drawer ou barra inferior** — mesma árvore, ergonomia de toque; ≤3 cores de marca + semânticas.
- **Repo:** monorepo; CI por caminho se grande; dev/homolog/prod.
- **Revisão:** severidades em §8 da referência.

## Conflito

1. REQ/IU aprovados e decisão explícita da pessoa neste chat.  
2. Esta skill (`referencia-decisoes.md`).  
3. Padrão local em `.cursor/decisoes/` do projeto.

Exceção à norma, prefixo ou 3FN exige **uma linha no ADR** (ganho ou nível mínimo declarado).