# IU-XXX — [título]

## Status

BLOQUEADO | PRONTO_PARA_TESTES | RED | VALIDADO | APROVADO

## Referências

- REQ-XXX
- ADR-XXX, se houver
- Contrato visual, se houver tela

## Objetivo

[O que existe ao final]

## Escopo

- [item]

## Fora de escopo

- [item]

## Tem tela

sim | não

## Limites

- [porta, contexto, o que o domínio não pode conhecer]

## Tradeoff

- Ganha:
- Perde:
- Se o desempenho importa, pode relaxar:
- Não pode relaxar:

## Critérios de aceite

- [ ] [comportamento testável]

## Funções por ciclo

Cada bloco é uma **entrega revisável**: fatia vertical que a pessoa avalia no sistema em uma sessão (fluxo, tela ou API utilizável), não um cenário isolado de teste unitário. Vários critérios e vários testes podem — e em geral devem — viver no mesmo bloco. Com **front** no escopo, o bloco inclui backend **e** UI do mesmo fluxo no mesmo ciclo (rule `13-entrega-vertical-backend-front`); não planeje entrega revisável só de API para depois a tela.

Cada bloco espelha um item da lista em `estado.md`. Um ciclo tester → developer cobre **todo** o bloco (todos os critérios). O portão humano é por bloco, não por teste.

Tamanho: prefira 1–2 blocos por IU; no máximo 3 salvo dependência forte entre partes. Não abra bloco novo só para o segundo critério do mesmo fluxo.

### [nome da entrega 1]

- Critérios desta entrega (todos no mesmo ciclo tester → developer):
- Arquivos prováveis:
- O que a pessoa abre e experimenta no portão:

### [nome da entrega 2]

- Critérios desta entrega:
- Arquivos prováveis:
- O que a pessoa abre e experimenta no portão:

## Testes exigidos

- Unidade:
- Integração:

## Validação

Orientação por tema (segurança, arquitetura, performance, UI): skill `validacao-sensores` em `~/.cursor/skills/`. Listar **só sensores deste bloco**; escopo estreito para evitar falso positivo e lentidão.

Preferir comandos one-shot (test, build). Servidor `dev`/`watch` só se não houver alternativa. O comando de teste usa perfil/ambiente **isolado** — não o banco de `dev` do README (rule `12-testes-isolados-sem-residuos`).

`servidor_persiste_ate_teste`: não | sim — se `sim`, comando mínimo para a pessoa no portão `AGUARDANDO_TESTE` (o agente não deixa processo órfão).

Obrigatório em mudança de código:

- `[testes novos]` — esperado: sucesso
- `[testes preexistentes da área]` — esperado: sucesso
- `[compilação ou análise estática do projeto, se houver]` — esperado: sucesso

Conforme o escopo, quando a unidade os alcançar:

- `[suíte | banco | API | contrato | build]` — esperado: sucesso

Conforme o risco, quando a IU o tiver:

- `[segurança | desempenho | concorrência | migração | compatibilidade]` — esperado: sucesso

Comando ausente ou não executado: `NAO_EXECUTADO`. Isso não aprova.

## Risco

BAIXO | MEDIO | ALTO
