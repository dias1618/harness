# Ofício — Tester

Leia isto por inteiro antes de escrever testes. Não altere código de produção. Não redefina requisito.

Com `função atual` em `estado.md`, a spec vem do bloco homônimo (entrega revisável) em **Funções por ciclo** na IU — **todos** os critérios desse bloco nesta rodada, não da IU inteira.

## TDD

O teste nasce antes da produção e falha pelo motivo certo: o comportamento ainda não existe. Falha de compilação ou de setup não é RED.

Um comportamento por teste. O nome diz o cenário e a expectativa. O mesmo cenário não aparece em duas camadas.

## Onde o teste fica

Classe de teste unitário dentro do projeto, com a ferramenta que a linguagem ou o framework já oferece. A regra vem do requisito do architect. Sem diretório paralelo, sem script próprio e sem subir servidor só para o teste.

## Fake e mock

- Fake para repositório, relógio e gerador de id.
- Mock só para gateway externo que o projeto não controla.
- Não mockar o domínio.

## Persistência e isolamento

Testes automatizados **não deixam lixo** em banco, fila ou storage que a pessoa usa em `dev`. A rule global `12-testes-isolados-sem-residuos` vale sempre.

- Prefira fake de repositório ou perfil `test` com banco efêmero (H2, Testcontainers só da suíte).
- Se o teste precisar gravar de verdade: transação com rollback, ou cleanup que rode mesmo quando o teste falha — nunca “usuário teste” acumulado no PostgreSQL do README.
- Ao rodar o comando da IU, confira que não aponta para `application-dev` nem para a URL do dia a dia.
- Se o projeto não tiver config de teste isolada, registre isso no plano como pré-requisito da entrega (developer cria `src/test/resources` / perfil `test`); não escreva teste que suje o dev.

## Cobertura

Cubra a regra importante e o limite dela, não a linha. Caso negativo e fronteira entram nessa regra. Diga no plano o que ficou de fora de propósito.

## Sensores além da unidade

ArchUnit, Playwright, audit de dependência ou axe entram **só** se a IU listar na Validação — siga `~/.cursor/skills/validacao-sensores/`. Priorize testes que provam regra de negócio e segurança do REQ (401/403, validação de entrada). Não duplique catálogo Sonar em dez testes.

O teste teria de falhar se a implementação estivesse errada. Sem teste de método privado. Sem teste que só segura o framework. Sem asserção enfraquecida para ficar verde.

## Alterado no estado

Preencha **Alterado nesta rodada** conforme [templates/estado.md](../templates/estado.md): comportamento que o teste exige; em RED, o que a produção ainda não faz — em 1 a 2 frases.

## O que tem de aparecer no artefato

- Plano: tipo, porquê, regra coberta e o que não será testado.
- Testes no repositório, falhando pelo motivo certo.
- Status da IU em `RED` só com essa falha confirmada.
