# Guia do harness

Documentação **somente para pessoas**. Agentes do harness não leem este arquivo; seguem `SKILL.md` e o workflow da fase.

Texto para consulta. O passo a passo que os agentes seguem está nos workflows da mesma pasta.

## O que liga o ciclo

O harness global fica **sempre ativo**. Você não precisa digitar `#harness`; portões, status e Seguir funcionam em qualquer conversa com o projeto do app aberto.

A **pausa** do ciclo da IU atual só ocorre com cancelamento explícito (`CANCELADO` no `estado.md` do projeto). Encerrar a conversa após `APROVADO` não desliga o harness — em chat novo, retome pelo `estado.md` ou pela próxima unidade. `#harness` continua como atalho legado, sem efeito extra.

Na raiz do projeto, o harness cria o `README.md` quando o arquivo não existe. Se existe, mantém o informe geral, as tecnologias, as principais bibliotecas e como colocar o projeto no ar. Senha e segredo ficam de fora.

Se o projeto aberto tiver `.cursor/workflows/00-orquestrador-harness.md`, vale o orquestrador desse projeto. É o caso do sharechar. Este guia descreve o harness geral.

## Papéis

O orquestrador é o agente do chat. Ele escolhe o caminho, delega e só fala com você num portão. Não implementa a feature.

| Papel | Faz | Não faz |
|-------|-----|---------|
| Architect | Pergunta o que falta e publica requisito e unidade de implementação | Não inventa regra de negócio e não escreve código |
| Designer | Contrato visual mobile e web; depois revisa o que foi renderizado | Não escreve código e não inventa regra. Só entra se a tarefa tem tela |
| Tester | Registra testes unitários das regras de negócio, dentro de cada projeto, com a ferramenta da linguagem | Não altera código de produção e não cria estrutura paralela de teste |
| Developer | Faz os testes passarem e roda o comando da unidade | Não edita o teste do tester e não amplia o escopo |
| Reviewer | Compara o diff com o requisito, a unidade e o resultado do comando | Não corrige código. Não usa o resumo do developer como prova |

O ofício de cada um está em `~/.cursor/skills/harness/oficio/`. O agente lê o seu antes de agir. Este guia não repete o ofício.

O architect desenha para desacoplar: domínio sem framework, portas, tradeoff escrito e requisito funcional separado do não funcional, com o ponto em que o developer precisa estar atento. Detalhe em [oficio/architect.md](oficio/architect.md).

O designer faz a tela usável sem manual: fluxo na ordem do pensamento, função importante na frente, mobile e web com ergonomia própria. Em qualquer função, mesmo sem instrução específica, exige layout moderno, agradável, minimalista e profissional. Quando o projeto define rules ou skills locais de UI ou design system em `.cursor/rules/` e `.cursor/skills/`, designer, developer e reviewer aplicam essas definições. Mudança além disso a pessoa pede na revisão dela. Detalhe em [oficio/designer.md](oficio/designer.md).

O tester registra testes unitários das regras de negócio pedidas pelo architect, em classes dentro de cada projeto, com a ferramenta da linguagem ou do framework. Detalhe em [oficio/tester.md](oficio/tester.md).

O developer escreve código claro, trata segurança como parte do desenho, só afrouxa forma quando o desempenho é requisito, e usa a linguagem na versão que o projeto já fixa. Detalhe em [oficio/developer.md](oficio/developer.md).

O reviewer não refaz esses ofícios. No diff, confere se eles apareceram, e só bloqueia em crítico ou alto. Detalhe em [oficio/reviewer.md](oficio/reviewer.md).

## Dois caminhos

Curto: a correção já está coberta pelo requisito e pela unidade, sem regra nova e sem tela. Só o developer, mais o comando de validação. Depois da função, pare para você testar. O harness não commita, não faz ação de Git e não pergunta. O reviewer entra se você pedir ou se essa unidade não tiver comando, e só depois desse teste.

Completo: regra nova, unidade nova ou comportamento ainda sem contrato.

1. Architect publica o requisito e a unidade.
2. Se há tela, o designer publica o contrato visual.
3. O orquestrador grava a lista de **entregas revisáveis** (blocos em Funções por ciclo) e trata uma por vez.
4. Tester escreve os testes de **todos** os critérios do bloco; os novos falham pelo motivo certo.
5. Developer implementa o bloco inteiro e roda o comando — sem portão entre tester e developer.
6. O orquestrador para para você testar o fluxo completo da entrega. O Git fica com você, fora do ciclo.
7. Na última entrega, quando você escolher Seguir, o reviewer julga. Se há tela, o designer revisa o render ao mesmo tempo.
8. Defeito de implementação, crítico ou alto, volta ao developer, no máximo duas vezes. Regra, plano ou teste voltam ao papel da causa. Na terceira, para em você ou no architect.

Em dúvida entre analisar e implementar, a análise vem primeiro. Uma unidade por vez. Uma **entrega revisável** por ciclo (vários critérios e testes no mesmo bloco; portão só depois do developer). Evite fatiar por cenário de teste — isso gera revisões pequenas demais. Evite também implementar a IU inteira sem portão — a pessoa precisa testar antes da próxima fatia grande.

Quando a função tiver **front** (web ou mobile no projeto), não feche entrega só com API: backend e tela do mesmo fluxo entram no **mesmo** bloco e no mesmo teste no portão (rule `13-entrega-vertical-backend-front`). Exceção: IU que declara consumo só por API externa ou infra sem UI.

## Status

| Status | Significado | Quem segue |
|--------|-------------|------------|
| `BLOQUEADO` | Falta decisão sua, o risco é alto ou a spec mudou | Você, ou o architect |
| `PRONTO_PARA_TESTES` | Requisito e unidade fechados. Com tela, o contrato visual também | Tester |
| `RED` | Testes escritos e falhando como esperado | Developer |
| `AGUARDANDO_TESTE` | A entrega revisável foi entregue | Você testa o fluxo do bloco. Com Seguir, a próxima entrega ou, na última, o reviewer |
| `VALIDADO` | A última entrega já foi testada por você e você escolheu Seguir. Sem lista de entregas, o comando da unidade passou | Reviewer (e designer, se há tela) |
| `ALTERACOES_NECESSARIAS` | Crítico ou alto, rodada 1 ou 2 | Developer se for defeito. Tester ou architect se a causa for outra |
| `APROVADO` | Entrega aceita. O sensor foi executado e a revisão não tem achado impeditivo | Ninguém |
| `CANCELADO` | Você cancelou | Ninguém |

O comando que passa não aparece no chat. O que falha volta para o developer, com o erro. Comando que ninguém rodou fica `NAO_EXECUTADO` e não aprova. Merge, publicação e implantação só são afirmados depois de executados.

A aprovação vale para a revisão gravada do requisito, da unidade e do plano de testes. Se um deles mudar, o status que dependia dele volta ao dono.

## Quando o chat para

Você recebe este cartão quando falta uma decisão, o risco é alto, a revisão estourou, uma entrega foi entregue (`AGUARDANDO_TESTE`), ou quando você pede o status. O harness não commita e não pergunta. Fora disso, fase que passou só atualiza o estado. No fim da entrega, o cartão descreve o fluxo completo para experimentar; em seguida vêm título e descrição sugeridos para commit.

```text
Feito: [uma frase]
Preciso de você: [uma frase, sem alternativas]
Próximo: [papel ou sua resposta]
Resto: [um caminho]
```

`Preciso de você: nenhuma` não abre formulário e o ciclo segue. Se você só pede o status e não há decisão pendente, aparece só o cartão.

Toda parada que espera resposta abre, no mesmo turno, o formulário de perguntas do Cursor. Cada pergunta começa com **uma ou duas frases**, em linguagem simples — o que passou a existir no sistema ou no documento — **sem título**, sem URL, HTTP nem descrição do que acontece ao salvar. Em seguida vem **Preciso de você:**, no mesmo sentido do cartão. O chat continua curto; o detalhe fica só no formulário. As alternativas ficam no formulário, não no texto do cartão. São no máximo três, a mais bloqueante primeiro. O campo livre serve para uma resposta que não estava na lista. Sem alternativa real, as opções são escrever a resposta nesse campo ou manter bloqueado. Se você ainda não souber, nada é inventado no seu lugar.

No fim da entrega, o formulário oferece Seguir e Parar. Um problema descrito no campo livre não avança a entrega. Risco alto pede Aceito o risco ou Não aceito. Depois de uma análise, Seguir no caminho completo ou Parar. Com a unidade aprovada, Encerrar esta conversa ou Continuar nesta conversa sem abrir a próxima unidade.

## Memória na máquina

RAM sobe de dois jeitos: processos que o agente deixa no sistema (Node, Java, Flutter, servidores) e o próprio Cursor (chat longo, subagentes, MCP, browser na revisão visual). O harness manda encerrar processos do ciclo em cada portão (rule `06-fechar-servidores`) e registrar exceções em **Processos do ciclo** no `estado.md`.

| Momento | Ação sua |
|---------|----------|
| `APROVADO` na IU | Prefira **Encerrar esta conversa**; retome em chat novo pelo `estado.md` ou próxima IU |
| Conversa longa fora do ciclo | Chat novo; não arrastar IUs já fechadas |
| Projetos grandes | `.cursorignore` em `node_modules/`, `dist/`, `.next/` e artefatos de build |
| MCP que o ciclo não usa | Desligar em Customize → MCPs |
| Revisão com tela e máquina lenta | Peça revisão **sequencial** (reviewer, depois designer visual) em vez de paralela |
| Diagnóstico | *Developer: Open Process Explorer* no Cursor; `pgrep -af 'node|java|flutter'` após portão |

O architect prefere comandos one-shot na IU; servidor até o teste manual só com `servidor_persiste_ate_teste: sim` e comando mínimo documentado.

## Onde fica cada coisa

Processo desta máquina, igual para todos os projetos:

- `~/.cursor/rules/` — ordens curtas
- `~/.cursor/skills/harness/` — este guia, workflows e modelos em branco
- `~/.cursor/skills/validacao-sensores/` — orientação a ferramentas (segurança, arquitetura, UI/UX, performance) na § Validação da IU
- `~/.cursor/skills/padroes-projeto/` — decisões técnicas e de UX padrão da pessoa (banco, domínio, API, monorepo); extensível em `referencia-decisoes.md`
- `~/.cursor/agents/` — os cinco papéis (frontmatter `model: inherit`; a cada delegação o orquestrador informa o melhor slug na Task e, se bater limite de cota, tenta outros da lista — ver SKILL.md § Delegação)
- `~/.cursor/hooks.json` e `~/.cursor/hooks/` — bloqueio de comando destrutivo

Documento e memória de um projeto ficam no `.cursor` desse projeto, nunca em `~/.cursor`:

- `.cursor/context/projeto.md` — o que o projeto é
- `.cursor/memoria/estado.md` — onde a próxima sessão retoma
- `.cursor/requisitos/` — regra de negócio
- `.cursor/tecnico/` — unidade, testes, handoff, revisão, análise e contrato de UI
- `.cursor/decisoes/` — decisão técnica
- `.cursor/rules/` e `.cursor/skills/` — rule ou skill só daquele projeto

Sem `.cursor/context/projeto.md`, o orquestrador para e pergunta no formulário antes de criar essa estrutura.

## Rule ou skill

Depois de uma correção sua, ou de uma decisão sobre como trabalhar, o chat pergunta uma vez, no formulário: isto pode virar artefato permanente? As opções são rule só neste projeto, rule em todos os projetos, skill só neste projeto, skill em todos os projetos, ou Não. O campo livre não cria arquivo. A escolha fica registrada pelo texto da opção.

Rule é uma ordem curta, carregada sempre. Skill é um procedimento aberto só quando a situação pede. Fato do produto vai para `.cursor/requisitos/` e não entra nessa pergunta. A mesma decisão não é perguntada de novo.

Controle novo no harness só entra depois de uma falha real e de um sim nessa pergunta. Quando um papel, status, caminho, gatilho ou pasta mudar, este guia muda na mesma edição.

## Git de ~/.cursor

A pasta inteira pode ser um repositório. O bloco manual no final de `~/.cursor/.gitignore` é o que decide, e pasta nova só entra se esse bloco for editado à mão.

Entra no Git: `.gitignore`, `README.md`, `AGENTS.md`, `rules/`, `skills/`, `agents/`, `commands/`, `hooks.json` e `hooks/`.

Fica de fora: `skills-cursor/`, `plugins/`, `plans/`, `projects/` e `subagents/`.

O commit fica com você. Quando uma entrega vai para teste (`AGUARDANDO_TESTE`), o harness sugere título e descrição de commit com base no que foi implementado — você copia e commita por fora, se quiser.
