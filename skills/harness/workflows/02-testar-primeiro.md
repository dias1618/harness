# Workflow — Testar primeiro (tester)

Testes em RED, sem tocar produção.

Antes de escrever, leia `~/.cursor/skills/harness/oficio/tester.md` por inteiro.

## Pré-condição

IU em `PRONTO_PARA_TESTES`. Se a IU tem tela, `.cursor/tecnico/ui/IU-XXX-ui.md` já existe.

## 1. Contexto

Leia `.cursor/memoria/estado.md` e o bloco da **função atual** (entrega revisável) na seção **Funções por ciclo** da IU. Abra REQ e ADRs para todos os critérios desse bloco. Não leia a IU inteira se o bloco bastar. Código: `glob`/`grep` para achar onde os testes moram; evite ler arquivos grandes inteiros.

## 2. Plano

Grave `.cursor/tecnico/planos-testes/IU-XXX-plano.md` ([plano-testes.md](../templates/plano-testes.md)). Se o plano já existe, não o substitua. **Todos** os critérios do bloco da entrega atual têm ao menos um teste nesta rodada. Critério de entrega futura fica para o ciclo dela.

## 3. Testes

Testes unitários de **todos** os critérios do bloco da entrega atual, em classe dentro do projeto, com a ferramenta da linguagem ou do framework. Não escreva teste de entrega futura. Não crie diretório paralelo, script próprio nem servidor só para o teste. Um comportamento por teste; vários testes por entrega são esperados.

## 4. Executar

Rode o comando da IU. Antes, confira que a suíte não usa datasource, fila ou storage de `dev` compartilhado (rule `12-testes-isolados-sem-residuos`). Se só existir perfil dev, status `BLOQUEADO` até haver config de teste isolada — não RED que polui o banco.

- Falha pelo motivo esperado nos testes **novos** da entrega atual (comportamento ainda ausente): status `RED` e `LIBERAR_DESENVOLVEDOR`. Testes de entregas anteriores podem passar.
- Falha de compilação ou setup: `BLOQUEADO`. Não entregue RED inválido.

Sucesso do comando com todos os testes novos da entrega passando é problema: pelo menos um teste novo da entrega tinha de falhar pelo motivo certo.

## 5. Devolução

Grave **Alterado nesta rodada** no [modelo](../templates/estado.md). Cartão de quatro linhas mais a recomendação numa linha: `LIBERAR_DESENVOLVEDOR`, `VOLTA_ARQUITETO` ou `BLOQUEADO`.
