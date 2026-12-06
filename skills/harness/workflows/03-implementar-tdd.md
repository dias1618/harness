# Workflow — Implementar (developer)

Levar a entrega atual (bloco em **Funções por ciclo**) de `RED` a `AGUARDANDO_TESTE` sem alterar teste do tester.

Antes de editar, leia `~/.cursor/skills/harness/oficio/developer.md` por inteiro.

## Pré-condição

IU em `RED` e tester liberou. No caminho curto, a IU já está contratada e os testes existentes cobrem a correção; se não houver teste, pare e volte ao caminho completo.

## 1. Contexto

Leia `estado.md` e o bloco da **função atual** em **Funções por ciclo** na IU. REQ e contrato visual só se o bloco ou o critério exigir. Testes do tester para esta função primeiro. Código: `glob`/`grep` antes de `read` em arquivo grande; caminhos, não corpos colados.

## 2. GREEN e REFACTOR

A solução mais simples que cumpre **todos** os critérios do bloco e faz passar **todos** os testes novos da entrega atual. Depois, clareza sem mudar comportamento. Não antecipe a próxima entrega. Não pare em `AGUARDANDO_TESTE` com critério do bloco ou teste novo ainda falhando. Com front no escopo do bloco, inclua a UI do fluxo no mesmo ciclo (rule `13-entrega-vertical-backend-front`).

Proibido editar teste do tester, ampliar escopo ou mudar arquitetura fora da IU. Se precisar, pare em `BLOQUEADO`. Não commite e não faça ação de Git. O ciclo também não, e não pergunta.

## 3. Sensor

Rode cada comando da seção Validação da IU. Só esses. Suíte e build não entram por conta própria.

- Passou: uma linha no handoff, `PASS`. Não descreva o que foi checado.
- Falhou: o erro acionável volta para você. Corrija e rode de novo. Não chame a pessoa.
- Ausente ou não executado: `NAO_EXECUTADO` no handoff. Isso não aprova. No caminho curto, o reviewer entra por causa dessa falta.

Não afirme merge, publicação nem implantação. Essas operações só contam depois de executadas.

Depois do sensor, derrube servidor ou watcher que tenha subido para o comando, salvo a IU marcar `servidor_persiste_ate_teste: sim` na seção Validação. Nesse caso, registre em `estado.md` em **Processos do ciclo** (porta, comando, encerrar no portão `AGUARDANDO_TESTE`). Sem a exceção, não deixe processo do agente rodando após o sensor.

## 4. Handoff

Grave `.cursor/tecnico/handoffs/IU-XXX-handoff.md` ([handoff-desenvolvedor.md](../templates/handoff-desenvolvedor.md)). Marque todos os critérios do bloco da entrega atual. Não marque critério de entrega futura. Não use `VALIDADO` enquanto a pessoa não tiver testado a última entrega.

Atualize `estado.md` para `AGUARDANDO_TESTE` e próximo papel `pessoa`. Em **Último cartão**, preencha **Alterado nesta rodada** e **Commit sugerido** (título e descrição) conforme o [modelo](../templates/estado.md) e [commit-sugerido.md](../templates/commit-sugerido.md). Devolva só o cartão de quatro linhas. O resumo do handoff não é evidência para reviewer nem designer.
