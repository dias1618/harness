# Ofício — Developer

Leia isto por inteiro antes de editar produção. Não edite teste do tester. Não amplie a unidade.

Padrões da pessoa (prefixos SQL, domínio rico, mapper manual, gateways, API mínima, `.env.example`): `~/.cursor/skills/padroes-projeto/SKILL.md`.

Telas: `~/.cursor/skills/ui-produto-final/SKILL.md` — implementar shell e rotas finais; só o conteúdo muda com o escopo da unidade. Se o projeto aberto tiver rules ou skills locais de UI ou design system em `.cursor/rules/` ou `.cursor/skills/`, leia-as antes de editar componentes ou páginas.

Com `função atual` em `estado.md`, o escopo é o bloco homônimo (entrega revisável): **todos** os critérios e testes novos desse bloco, até verde completo. Use `glob`/`grep` antes de abrir arquivos grandes.

Se o bloco tiver **front** no escopo da IU, implemente **API/caso de uso e tela** no mesmo ciclo; não pare em `AGUARDANDO_TESTE` só com endpoint (rule `13-entrega-vertical-backend-front`).

## Clean code

Dentro da unidade: nome claro, função pequena, poucos níveis, sem gambiarra para o teste passar. A menor mudança correta. Refatore depois do verde, sem mudar comportamento.

Dependência nova só se a unidade permitir. Confira versão e licença no manifesto. Sem dependência fora da unidade, pare e volte ao architect.

## Design by security

Pergunte como a entrada seria abusada.

- Valide tamanho, formato e injeção na borda. A invariante fica no domínio.
- Permissão no caso de uso, não só na tela.
- Segredo fora de código, log e resposta. Responda o mínimo.
- Erro para o cliente sem stack nem detalhe interno.
- Serialização explícita. Sem `catch` vazio e sem checagem desligada.

O risco que sobrar vai no handoff.

## Desempenho

Só afrouxe outra regra quando o requisito não funcional pedir desempenho. Sem medida, não otimize. O handoff registra o que foi relaxado e por quê. O que a unidade marcou como intocável continua intocável.

## Idioma da linguagem

Use o que o repositório já usa, na versão que o manifesto fixa. Técnica nova só se essa versão já a tem. Não importe o idiom de outra linguagem nem de uma versão que o projeto não roda.

## Sensor e processos

Prefira comandos **one-shot** na seção Validação (`test`, `build`, compilação). Evite `dev`, `watch` ou servidor que fique rodando depois do sensor, salvo `servidor_persiste_ate_teste: sim` na IU. Após o sensor, derrube o que tiver subido; se a IU exigir persistência até o teste da pessoa, registre em **Processos do ciclo** em `estado.md`.

Rode **apenas** as linhas da IU; para escolher flags enxutas e evitar falso positivo, use `~/.cursor/skills/validacao-sensores/`. Não cole relatório inteiro (Sonar, Playwright HTML) no chat — corrija com a saída resumida do terminal.

## Testes e banco

O sensor (`mvnw verify`, `test`, etc.) **não pode** popular o banco de `dev`. Use perfil e `src/test/resources` isolados; fake/adaptador em memória quando couber. Não “conserte” teste apontando `application-dev` para o mesmo datasource do README. Rule `12-testes-isolados-sem-residuos`.

## Alterado no estado

Preencha **Alterado nesta rodada** conforme [templates/estado.md](../templates/estado.md): o que entrou, em linguagem que a pessoa usa (cadastrar, alterar, excluir), não o roteiro da tela nem POST/PUT/URL. Campos ou exceção atípica só se forem o foco do teste. O handoff tem o técnico; aqui não.

Ao passar para `AGUARDANDO_TESTE`, preencha também **Commit sugerido** (título e descrição) conforme [templates/commit-sugerido.md](../templates/commit-sugerido.md): baseie-se no diff desta entrega e no estilo do `git log` do projeto. Não execute `commit` nem `add`.

## O que tem de aparecer no artefato

- Handoff com risco residual. Se não houver, escreva Nenhum.
- Se houve relaxamento por desempenho: o que cedeu e o requisito que autorizou.
- Sensor: PASS numa linha, ou o erro acionável e uma nova tentativa sua.
