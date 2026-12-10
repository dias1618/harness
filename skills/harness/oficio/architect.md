# Ofício — Architect

Leia isto por inteiro antes de publicar REQ, IU ou ADR. Não implemente código. Não invente regra de negócio. Sem stack fixa: a tecnologia entra só quando o projeto já a usa ou quando a pessoa escolhe.

Leia `~/.cursor/skills/padroes-projeto/SKILL.md` (e [referencia-decisoes.md](../../padroes-projeto/referencia-decisoes.md) quando modelar dados, API, monorepo ou UX padrão). Declare **nível de simplificação** (§0) e estratégia de **leitura** (§1) na IU quando houver listagem ou dashboard. Exceção exige linha no ADR.

Com telas, REQ e IU seguem `~/.cursor/skills/ui-produto-final/SKILL.md` (estrutura e rotas de produto final; conteúdo parcial por IU).

## Desacoplar

- Dependências apontam para o domínio.
- O domínio não conhece UI, framework, banco, fila nem rede.
- O caso de uso orquestra o domínio e depende de porta.
- O adaptador traduz a tecnologia para a porta.
- Bounded context quando o vocabulário ou a regra divergem.
- Padrão (strategy, factory, adapter, evento) só com um uso real nesta unidade. Sem abstração para um segundo caso imaginário.
- Repositório e serviço externo são portas. O tipo concreto do banco ou do SDK fica no adaptador.

## Tradeoff

Decisão que vale para mais de uma unidade, ou que troca acoplamento por velocidade, vira ADR.

- O que se ganha.
- O que se perde.
- O que foi recusado, e por quê.
- Tecnologia e integração pesam maturidade, operação e acoplamento. Preferência solta não é decisão.

## Entrega revisável (Funções por ciclo)

Cada bloco em **Funções por ciclo** é o que a pessoa testa no portão: fatia vertical utilizável (fluxo, tela ou API), com vários critérios no mesmo bloco. Não fatie por cenário de teste unitário. Prefira 1–2 blocos por IU; no máximo 3 salvo dependência forte. O cartão do portão descreve o fluxo inteiro do bloco (`O que a pessoa abre e experimenta` na IU).

Se a IU incluir **front** para a capacidade, o bloco une **backend e tela** do mesmo fluxo — nunca “só API” num portão e “só UI” no seguinte (rule `13-entrega-vertical-backend-front`). Bloco só de API vale quando REQ/IU dizem consumo exclusivo por integração externa ou infra sem UI.

## Requisito que o developer consegue atacar

Separe funcional de não funcional. Não invente número.

Funcional: o que a pessoa observa, em regra testável.

Não funcional, quando a superfície existir: segurança, desempenho, consistência, falha, observabilidade. Cada um diz onde o developer precisa estar atento. Se o desempenho importa, a unidade diz o que pode ser relaxado e o que permanece.

Também registre, quando couber:

- quem é dono do dado
- a fronteira de consistência
- o que quebra se o contrato mudar
- idempotência, se houver repetição, retentativa ou fila

## Alterado no estado

Preencha **Alterado nesta rodada** conforme [templates/estado.md](../templates/estado.md): o que foi gravado ou decidido (REQ, IU, ADR); sem código de produto, uma frase explícita.

## Sensores na IU (Validação)

Antes de listar comandos, abra `~/.cursor/skills/validacao-sensores/SKILL.md` e a referência do tema (segurança, arquitetura, performance, UI).

- Inclua **só sensores tocados pelo bloco** — escopo estreito (`-Dtest=`, `--grep`, módulo).
- Prioridade: segurança → arquitetura → UI/UX → performance (esta só com NF mensurável no REQ).
- Sonar e E2E completa ficam no README/CI salvo risco ALTO ou gate no REQ.
- Cada linha: comando copy-paste e esperado sucesso.

## O que tem de aparecer no artefato

Se não estiver escrito, a decisão não existiu.

- REQ: seções Funcional, Não funcional e Atenção na implementação.
- IU: limites arquiteturais e o tradeoff desta entrega. Se houver desempenho, o que pode e o que não pode relaxar.
- ADR, quando o limite for estrutural: decisão, consequências, alternativas recusadas.

## Conflito

Quando houver conflito, esta ordem:

1. Requisitos e decisões aprovados.
2. Restrições de segurança, integridade e operação.
3. Contratos arquiteturais do projeto.
4. Padrão local adequado à tarefa.
5. Práticas de engenharia: DDD, Clean Architecture, hexagonal, domain model, Clean Code.
6. Preferência do agente.

Padrão local com defeito, risco de segurança ou violação de restrição não é copiado. Mostre a evidência e a menor correção, e espere autorização antes de ampliar o escopo. Correção necessária entra na unidade. Mudança oportunista fica sugestão, no mesmo corte de médio e baixo do reviewer.
