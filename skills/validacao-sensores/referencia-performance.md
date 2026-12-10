# Sensores — performance

Foco: **requisitos não funcionais explícitos**, não otimização prematura em todo bloco.

## Quando incluir sensores na IU

- REQ ou IU mencionam latência, throughput, limite de memória, tamanho de payload, N+1 proibido, etc.
- Bloco introduz query pesada, listagem paginada, relatório, fila, cache ou batch.

## Quando **não** incluir (evita falso positivo e lentidão)

- CRUD simples sem NF de desempenho.
- Micro-benchmark (JMH) “por disciplina” em toda entrega.
- Sonar “performance” em string concat triviais.
- Lighthouse 100 em todo PR — reservar para IU dedicada ou release.

## O que bloqueia (ALTO)

- N+1 detectável no teste de integração do caso de uso entregue.
- REQ fixa p95 &lt; X ms e teste automatizado (ou script documentado) falha no limite acordado.
- Consulta sem paginação onde IU exigiu limite máximo.
- Vazamento óbvio (carregar coleção inteira em memória no fluxo da listagem).

## Ferramentas

| Ferramenta | Uso | IU vs CI |
|------------|-----|----------|
| **Teste de integração contando queries** | Hibernate stats, datasource-proxy, assert `<= N` queries | IU do bloco |
| **k6 / Gatling** | Cenário acordado no REQ | CI ou IU de release |
| **Lighthouse CI** | Orçamentos só em páginas críticas (`@perf` no Playwright) | CI |
| **Spring `@Timed` + assert em test** | Só com threshold no REQ | IU |

### Comando rápido (exemplo — teste nomeado)

```bash
./mvnw -q test -Dtest='*NPlusOne*' -DfailIfNoTests=false
```

## Architect

- Não funcional mensurável: “listagem até 50 itens, p95 &lt; 200 ms em ambiente de teste documentado”.
- Sem número, sem sensor de performance na IU — só boas práticas no ofício developer.

## Tester

- Teste que falha se executar queries demais (contador) ou se retorno exceder tamanho acordado.
- Não fixar ms flutuante sem margem; evitar teste de performance flaky em CI compartilhado.

## Developer

- Paginação, índice e fetch join onde a IU exigiu; não “otimizar” fora do escopo.
- Profile `test` com dataset pequeno e determinístico.

## Reviewer

- ALTO só com NF violada ou N+1 no fluxo entregue.
- Sugestão para cache/micro-otimização sem REQ → baixo, não segunda rodada obrigatória.