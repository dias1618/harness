# Estado

## IU

IU-XXX

## Caminho

curto | completo

## Status

BLOQUEADO | PRONTO_PARA_TESTES | RED | AGUARDANDO_TESTE | VALIDADO | ALTERACOES_NECESSARIAS | APROVADO | CANCELADO

## Revisão aceita

REQ, IU e plano de testes na revisão gravada. Artefato mudou: o status que dependia dele volta ao dono.

## Próximo papel

architect | designer | tester | developer | reviewer | pessoa

## Perguntas abertas

Nenhuma

ou, até três, a mais bloqueante primeiro:

- id: [curto]
  prompt: [pergunta autocontida; o agente do chat também coloca isso no AskQuestion, depois do resumo factual e de Preciso de você, quando for o caso]
  opcoes: [alternativas reais separadas por " | ", ou vazio]
  multipla: nao

## Último veredito

[uma frase]

## Último cartão

Feito:
Alterado nesta rodada:
[1 a 2 frases simples, linguagem de produto: o que a pessoa passa a fazer ou o artefato gravado. Cite campos ou recurso só se ajudar no teste; uma exceção só se for o ponto não óbvio (ex.: não exclui se houver vínculo). Evite rotas, query string, POST/PUT, títulos de tela, passo a passo de salvar, mensagem de sucesso, validação óbvia, o que não mudou; ~200 caracteres. Bom: "Ficha de e-mail gerencial: incluir e alterar pela listagem." | "Alteração de recurso pelos campos nome, tipo e ativo." | "Exclusão de recurso; falha se estiver vinculado a outro." | "Regra de desconto registrada no REQ-003 (sem código de produto)." | "Testes do desconto em RED; produção ainda sem o cálculo." Ruim: descrever URL, método HTTP e fluxo técnico da ficha.]
Preciso de você:
Próximo:
Resto:
Commit sugerido:
Título:
Descrição:

(preencher ao ir para `AGUARDANDO_TESTE`; ver [commit-sugerido.md](commit-sugerido.md). O agente do chat exibe título e descrição após o cartão; não entra no AskQuestion.)

## Função atual

[nome | nenhuma]

## Funções

Mesmos nomes e ordem da seção **Funções por ciclo** da IU. Cada item é uma entrega revisável (bloco com vários critérios), não um cenário de teste.

- [ ] [entrega revisável — fluxo que a pessoa testa no portão]

## Processos do ciclo

Nenhum

ou, se o agente deixou servidor até o portão (`servidor_persiste_ate_teste: sim` na IU):

- [porta] — [comando] — encerrar no portão AGUARDANDO_TESTE

## Decisões de trabalho já perguntadas

| Decisão | Escolha |
|---------|---------|
| | |
