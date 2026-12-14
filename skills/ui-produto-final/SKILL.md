---
name: ui-produto-final
description: >-
  Exige que toda tela use shell, rotas e UX de produto final; só o conteúdo
  varia por escopo da IU. Use ao especificar ou implementar UI, contrato
  visual (IU-*-ui), REQ com telas, revisão visual, ou quando surgir "tela
  mínima", "área de validação", stub visual ou hub só para testar entrega.
  Architect, designer, developer e reviewer no harness.
---

# UI de produto final

## Princípio

O designer **sempre** pensa em telas finais: mesmo que a entrega atual não traga todos os blocos do produto, ela traz **a estrutura, as rotas e o layout definitivos**. Na tela entram apenas os **elementos necessários** ao caso desta unidade; o resto não vira tela paralela de protótipo.

Duas dimensões:

| Dimensão | Nesta entrega | Sempre final desde já |
|----------|----------------|------------------------|
| **Conteúdo** | Só o que a IU exige (formulário, lista, ação) | — |
| **Forma** | — | App shell, nav, rotas, hierarquia, tipografia, espaçamento, estados (vazio/carregando/erro), mobile e web |

Código real (rule `03-codigo-real`) inclui **a casca da UI**, não só API e domínio.

## Papel a papel

### Designer

- Contrato descreve o **shell do app** (barra, drawer/tabs, breadcrumbs se houver) antes do detalhe do formulário.
- Cada rota tem **nome e lugar** de produto (não "Área autenticada", "Tela de teste", "Validação IU-003").
- Função nova desta IU: página ou modal **dentro** da nav final, com ação principal de negócio preservada na home quando já existir.
- Estados vazio: mensagem de produto, não página em branco com três botões de engenharia.

### Architect

- REQ/IU falam em **rotas e telas de produto**; proibido contratar "área mínima", "hub de validação" ou equivalente como artefato permanente.
- Se o módulo de negócio vem depois, a IU atual **define ou estende** a home e a nav reais (mesmo com conteúdo stub honesto: "Pedidos em breve" **no layout de pedidos**, não numa tela solta).

### Developer

- Implementa o shell compartilhado cedo; novas IUs **encaixam** rotas nele.
- Não criar telas descartáveis só para o portão manual; o portão percorre fluxo de produto.
- Stub de conteúdo = slot vazio no layout final, não outro app visual.

### Tester

- Asserts de navegação e shell (rota, título de produto, presença da nav), não só botões isolados em landing de teste.

## Escopo parcial, layout completo

Exemplos válidos:

- Home de operação com nav completa; cardápio inativo no menu; área central com resumo do dia — só o bloco desta IU preenchido.
- Formulário "Criar operador" como rota **Equipe → Novo operador**, não como única página após login.

Inválido:

- Página sem nav que lista só ações da entrega atual.
- Tema ou estrutura que o próximo módulo "substituirá".

## Caso ilustrativo (não é a regra inteira)

Auth antes de pedidos: login no shell; pós-login na **home de negócio**; criar usuário em fluxo secundário. Ver `operacao_app` IU-003 como anti-exemplo de hub só de gestão de contas.

## Checklist (contrato, revisão, reviewer)

- [ ] Shell e navegação são os do produto lançado?
- [ ] Rotas e títulos são de domínio, não de ciclo de entrega?
- [ ] Só faltam **conteúdos** futuros, não outro desenho de app?
- [ ] Ação principal da tela segue hierarquia de produto?
- [ ] Nada de layout "temporário" que o designer não aprovaria em release?

Rules: `~/.cursor/rules/09-ui-produto-final.mdc`. Filosofia de fluxo e sistema visual: `~/.cursor/skills/filosofia-ux-visual/`; revisão: `~/.cursor/guards/ux-produto.md`.