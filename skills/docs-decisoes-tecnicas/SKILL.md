---
name: docs-decisoes-tecnicas
description: >
  Redige documentos técnicos de decisão por entrega, voltados a arquiteto
  (didáticos e pragmáticos), um arquivo datado por tema implementado, com
  detalhe e código só quando indispensável. Use ao concluir implementação com
  escolhas técnicas novas, ao documentar integrações ou trade-offs, ou quando
  a rule 08-docs-decisoes-tecnicas pedir registro em .cursor/decisoes/.
---

# Documentação de decisões técnicas

## Quando escrever

- Ao fechar uma entrega (bloco, IU ou tarefa) que introduziu ou alterou decisão técnica material: stack, boundaries, segurança, dados, contrato entre serviços, padrão de código incomum.
- Não antecipe decisões ainda não implementadas.
- Exceção: descreva impacto futuro em parágrafo curto quando a decisão de agora obrigar ou eliminar caminho depois.

## Onde gravar

| Situação | Pasta |
|----------|--------|
| Projeto com harness / `.cursor` do projeto | `.cursor/decisoes/` |
| ADR formal multi-IU do harness | Continue em `.cursor/decisoes/ADR/` com [decisao-adr.md](../harness/templates/decisao-adr.md) quando for limite transversal, não substitua pelo doc explicativo |
| Projeto só com `docs/` | `docs/decisoes/` ou equivalente já usado no repositório |

Nome do arquivo: `AAAA-MM-DD-titulo-curto.md` (data da entrega ou da decisão, kebab-case, sem números de ticket no nome).

## Público e voz

Leitor: arquiteto de software. Assume conhecimento de padrões comuns; não reensine REST, MVC ou git.

O didático está em **contexto → decisão → consequência → o que questionar**, não em glossário.

Evite listas de decretos; parágrafos curtos. Sem inflar com alternativas não avaliadas na prática.

Não use a skill `escrita` (entrevista de público); este formato já está fixo.

## Estrutura do documento

Copie e preencha (corte seções vazias):

```markdown
# [Título — o que foi feito nesta entrega]

**Data:** AAAA-MM-DD

## Por que agora

[1–3 parágrafos: problema ou restrição que motivou a entrega; o que mudou no sistema.]

## Decisão

[Alto nível: o que ficou decidido, em prosa. Se várias decisões pequenas, um parágrafo cada uma.]

## Como funciona no sistema

[Visão de fluxo ou componentes; diagrama ASCII ou Mermaid só se clarificar arquitetura.]

## Detalhe que importa

[Só preencha se houver técnica pouco usual, integração sensível ou comportamento não óbvio.]

## Trade-offs

[Só quando houver custo relevante: performance, operação, segurança, acoplamento, migração.]

## Impacto em trabalho futuro

[Só se a decisão atual prender ou simplificar entregas posteriores.]

## Trechos de referência

[Só trechos curtos indispensáveis; cite caminho no repositório.]

## O que um arquiteto pode questionar

[2–5 perguntas ou pontos de verificação objetivos — não retórica.]
```

## Código nos documentos

Inclua bloco de código quando:

- O fluxo não se entende sem ver a ordem das chamadas ou o contrato.
- A técnica é o ponto da decisão (middleware, policy, serializer custom, query atípica).
- A integração tem formato ou erro handling não padrão no projeto.

Omita boilerplate, imports óbvios e trechos que só repetem o que o arquivo já diz.

## Granularidade

- **Um arquivo = um tema coerente da entrega** (ex.: autenticação OAuth desta sprint, não “todo o backend”).
- Várias decisões triviais do mesmo tema podem compartilhar um arquivo.
- Decisão grande com trade-offs fortes: um arquivo; não misture com tema ortogonal.

## Critério de pronto

Outro arquiteto consegue, só com os arquivos desta rodada:

1. Explicar o que foi construído e por quê.
2. Apontar onde o sistema pode doer (trade-offs).
3. Formular perguntas úteis à equipe.

Se o conjunto passar de ~2 páginas por arquivo, corte repetição e mova detalhe operacional para código ou para README técnico do módulo.

## Checklist antes de encerrar

- [ ] Arquivo nomeado com data e título do que foi feito
- [ ] Só decisões da implementação atual (impacto futuro só se necessário)
- [ ] Detalhe baixo nível restrito a incomum / trade-off
- [ ] Código só onde o fluxo exige
- [ ] Seção “o que questionar” preenchida quando houver risco ou escolha discutível