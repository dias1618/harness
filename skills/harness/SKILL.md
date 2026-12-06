---
name: harness
description: Orquestra o ciclo #harness — caminho curto (developer e validação) ou completo (architect, tester, developer, reviewer, e designer se houver tela). No portão AGUARDANDO_TESTE sugere título e descrição de commit (pessoa commita por fora; ver templates/commit-sugerido.md). Cria o README do projeto quando não existir e o mantém com informe geral, tecnologias, principais bibliotecas e como colocar no ar. Use quando a sessão harness estiver ligada nesta conversa (primeira mensagem com #harness ou retomada em conversa nova), ao seguir .cursor/memoria/estado.md com status ativo, ou ao retomar IU; não exija #harness em todo turno. Não use se o projeto tiver .cursor/workflows/00-orquestrador-harness.md.
---

# Harness

`GUIA.md` é documentação para pessoas. Agentes não leem em runtime. Siga só o workflow da fase; não carregue os outros workflows nem o guia.

## Antes de delegar

1. Se existir `.cursor/workflows/00-orquestrador-harness.md` no projeto aberto, pare esta skill e siga o arquivo do projeto.
2. Se a raiz do workspace for `~/.cursor`, não crie requisito nem memória aqui. Diga para abrir o projeto do produto.
3. Sem `.cursor/context/projeto.md`, pare e pergunte no formulário, como pergunta aberta. Não invente produto.
4. Leia `.cursor/memoria/estado.md` quando existir. É a memória da sessão, não o chat.
5. Na raiz do projeto, sempre manter o README dessa forma ou criá-lo quando não existir. Dessa forma: informe geral sobre o projeto, indicando suas tecnologias, principais bibliotecas, e também como colocar esse projeto no ar. Senha e segredo não entram no arquivo.

## Sessão na conversa

`#harness` na **primeira** mensagem que liga o harness neste chat (ou na primeira de uma **conversa nova** ao retomar `estado.md`). Enquanto a sessão estiver ligada, leia e siga esta skill em **todo turno** da conversa, mesmo sem a tag — respostas de portão, status, Seguir e etapas delegadas.

Sessão **desligada** quando: ainda não houve `#harness` neste chat; `estado.md` com `CANCELADO`; ou a pessoa escolheu encerrar após `APROVADO`. Fora de sessão ligada, pedido sem `#harness` fica fora do ciclo. Cancelamento explícito grava `CANCELADO` e desliga a sessão.

## Caminho

Classifique antes de delegar. Na dúvida entre curto e completo, prove que falta contrato; senão escolha **curto**.

Declare em `estado.md`: curto ou completo.

- **Curto.** REQ e IU já cobrem a correção, sem regra nova e sem tela. Delegue só o developer ([03](workflows/03-implementar-tdd.md)). Depois da função, pare para a pessoa testar. Sem commit e sem pergunta de Git. Reviewer só se a pessoa pedir ou se a IU não tiver comando de validação, e só depois desse teste.
- **Completo.** [00](workflows/00-orquestrador.md). Análise primeiro se houver dúvida. Com tela, [06](workflows/06-designer.md) antes do tester. Uma entrega revisável (bloco em **Funções por ciclo**) por vez; tester e developer do mesmo bloco seguem sem portão entre si. Com front no escopo da IU, cada bloco é **vertical** (backend + tela do fluxo no mesmo ciclo; rule `13-entrega-vertical-backend-front`) — não fatiar API e UI em entregas separadas. A revisão visual e o reviewer entram só depois da última entrega, quando a pessoa escolher Seguir.

Com `APROVADO` na IU, pare e abra o formulário da conversa nova (ver `00-conversa`).

## Delegação

Passe ao subagente apenas: pedido em uma frase; caminhos de `estado.md`, REQ, IU, plano, handoff ou revisão; status; `função atual`; rodada; proibições. Sem resumo do chat, sem corpo de REQ, IU, handoff ou diff.

O subagente grava o artefato no `.cursor/` do projeto e devolve só o cartão em [templates/cartao-humano.md](templates/cartao-humano.md). Se `Preciso de você` for `nenhuma`, continue (tester → developer na mesma entrega). Entrega em `AGUARDANDO_TESTE` não é `nenhuma`: pare, mostre o cartão com o fluxo completo para experimentar, depois a **sugestão de commit** lida de `estado.md` ([commit-sugerido.md](templates/commit-sugerido.md)), e abra o formulário. Sem commit e sem pergunta de Git. Pergunta aberta interrompe a delegação. Um papel não responde dúvida de outro e não abre o formulário.

## Portões

Antes de cada portão que espera resposta, encerre processos do ciclo (rule `06-fechar-servidores`): servidores e jobs em background que o agente iniciou; alinhe **Processos do ciclo** em `estado.md` com `Nenhum`, salvo exceção na IU (ver workflow [03](workflows/03-implementar-tdd.md)).

Pare e fale com a pessoa quando faltar regra de negócio, o risco da IU for ALTO sem aceite, o RED for inválido, a revisão chegar à terceira rodada, ou uma entrega revisável tiver ido a `AGUARDANDO_TESTE`. Sem commit e sem pergunta de Git. A próxima entrega espera Seguir. Na última, Seguir chama o reviewer e, se houver tela, o designer visual.

Só o agente do chat abre o formulário AskQuestion, no mesmo turno do cartão. Cada `prompt` é autocontido, nesta ordem: texto de **Alterado nesta rodada** em **Último cartão** de `estado.md`, **sem rótulo** (1 a 2 frases simples, linguagem de produto; se vazio, uma frase a partir de `Feito:`); **Preciso de você:** com a instrução; depois a pergunta. Tom e exemplos: [templates/estado.md](templates/estado.md). Não repita só as opções na mensagem do chat. `Preciso de você: nenhuma` não abre formulário. Pedido de status sem decisão pendente mostra só o cartão. Até três perguntas, a mais bloqueante primeiro, só se forem independentes. A recomendada, se existir, vai na frente com `(Recommended)`.

O papel grava o resumo no campo **Alterado nesta rodada** e a pergunta em `estado.md` e devolve o cartão de quatro linhas. O pai monta o formulário com resumo sem rótulo, `Preciso de você:` e Perguntas abertas. Campo livre é a resposta da pessoa, não um palpite do agente. Sem alternativa real, as opções são `A resposta está no campo livre` e `Ainda não sei — manter bloqueado`. Alternativa que o papel já encontrou entra no lugar desse par. O texto livre, quando for fato do produto, vira regra em `.cursor/requisitos/`. `Ainda não sei — manter bloqueado` deixa o status em `BLOQUEADO`.

- Fim de entrega: o cartão descreve o fluxo completo do bloco. Opções: Seguir, Parar. Problema no campo livre não avança a entrega.
- Risco alto: Aceito o risco, Não aceito.
- Depois da análise: Seguir no caminho completo, Parar.
- IU aprovada: Encerrar esta conversa, Continuar nesta conversa sem abrir a próxima unidade.
- Rule ou skill: as cinco opções de `00-conversa`. Campo livre não cria arquivo. A escolha gravada é o texto da opção.

## Manutenção

Controle novo só depois de uma falha real, com o sim da pergunta de rule ou skill, e com essa falha escrita numa linha. Tire o controle quando ficar redundante. Mudou papel, status, caminho, gatilho ou pasta: atualize [GUIA.md](GUIA.md) na mesma edição.

Cada papel lê o próprio arquivo em [oficio](oficio) antes de agir.

Workflows: [00](workflows/00-orquestrador.md) [01](workflows/01-descobrir-requisitos.md) [02](workflows/02-testar-primeiro.md) [03](workflows/03-implementar-tdd.md) [04](workflows/04-revisar-entrega.md) [05](workflows/05-corrigir-revisao.md) [06](workflows/06-designer.md).
