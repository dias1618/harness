---
name: filosofia-ux-visual
description: >-
  Filosofia de fluxo e sistema visual da pessoa para apps novos — ordem do
  pensamento, função núcleo na frente, shell web/mobile, estados vazios, uma
  ação primária, tema completo e componentes compartilhados. Use ao definir
  contrato visual (IU-*-ui), REQ com telas, redesign, revisão visual ou quando
  o projeto ainda não tem design system local. Complementa ui-produto-final e
  padroes-projeto §6; caso concreto em referencia-lista-mercado.md.
---

# Filosofia UX e visual

Decisões **transversais** a qualquer aplicativo da pessoa. Não prescreve cor de marca nem domínio — isso vai no contrato do projeto (`projeto.md`, `IU-*-ui.md`). Prescreve **como** pensar telas e fluxos.

Conflito: REQ/IU aprovados e decisão explícita neste chat > contrato visual do projeto > esta skill > defaults de `padroes-projeto`.

## Princípios (fluxo)

1. **Sem manual** — a pessoa conclui o fluxo na ordem em que pensa; rótulos e hierarquia substituem treinamento.
2. **Função núcleo na frente** — o que o produto existe para fazer é a home após onboarding (ou login, se houver); satélites (histórico, configuração, cadastros auxiliares) recuam no menu.
3. **Uma ação primária por contexto** — FAB, botão cheio na barra fixa ou CTA único no vazio; secundárias em overflow, chips ou rodapé do formulário.
4. **Reconhecimento > memorização** — rota ativa visível na nav; sessão em andamento (compra, rascunho, fila) aparece no drawer com subtítulo de progresso quando fizer sentido.
5. **Destrutiva com confirmação** — exclusão e cancelamento de sessão pedem diálogo claro.
6. **Erro no lugar** — validação ao lado do campo; falha global em snackbar ou banner semântico.

## Princípios (forma)

1. **Produto final** — ver `~/.cursor/skills/ui-produto-final/`; esta skill detalha *como* preencher o contrato.
2. **Shell por largura** (breakpoint de referência **840px**):
   - **Estreito:** drawer por ícone **ou** barra inferior — mesma árvore de rotas; telas empilhadas com **voltar**, sem drawer.
   - **Largo:** nav persistente (drawer fixo ou rail); conteúdo de leitura **centralizado** (faixa ~560–640px); FAB frequente vira **botão no topo do conteúdo** quando a ergonomia web for melhor.
3. **Tema no arquivo de tema, não só na AppBar** — cards, inputs, chips, tipografia e listas seguem tokens; evitar `ListTile` + `Card` cru sem componente do app.
4. **Calmo e minimalista** — até **três cores de marca** + neutros + semânticos (erro/aviso/sucesso); sem gradientes chamativos; ícones outline coerentes com o design system.
5. **Ritmo espacial fixo** — padding de página ~16dp; raio de card/campo **12dp**; sheets **16dp** no topo; linha tocável **≥ 48dp**.

## Onboarding e identidade leve

- **Primeira abertura:** tela cheia **sem** shell de nav; uma pergunta essencial se o produto precisar (ex.: como chamar a pessoa); botão principal desabilitado até entrada válida.
- **Depois:** entrada direto na função núcleo com nav disponível.
- **Drawer / cabeçalho da nav:** saudação com o que foi salvo; não competir com o título da rota atual.

## Estados obrigatórios em listas e formulários

| Estado | Padrão |
|--------|--------|
| **Vazio** | Ícone em círculo com cor de container da marca + título + uma frase + **um** CTA quando o fluxo natural começa ali |
| **Carregando** | Indicador central discreto na cor primária |
| **Erro de rede/ação** | Snackbar ou banner semântico |
| **Vazio “sem saída”** | Sem CTA que fur o fluxo do domínio (ex.: histórico vazio não simula criar registro fora do fluxo núcleo) |

Componentes conceituais (nomes no código do projeto): `EmptyState`, `StickyActionBar`, `PageSectionHeader`, cards de lista nomeados — ver [referencia-componentes.md](referencia-componentes.md).

## Cadastros e configuração

- Mesmo fluxo em telas equivalentes: salvar, voltar, excluir com confirmação, vazio com CTA de criar.
- **Configurações:** agrupar em cards com título de seção; evitar sequência de switches soltos na tela.
- **Listas de item:** preferir **menu overflow** **ou** gesto destrutivo (swipe), não os dois redundantes na mesma linha.
- Campos opcionais em fluxo móvel intenso: segunda linha ou expansão, não poluir a linha principal.

## Contrato visual do projeto

Ao abrir IU com tela, o designer preenche `IU-*-ui.md` com:

- Tokens de cor (hex ou design system) e escala tipográfica fixa
- Wireframe textual por rota
- Tabela **ação primária por rota**
- Seção **Não fazer** herdada desta filosofia + específicos do produto

Template enxuto: [referencia-componentes.md](referencia-componentes.md#template-contrato).

## Papel a papel

| Papel | Uso |
|-------|-----|
| **Architect** | `O que a pessoa abre e experimenta` segue ordem dos princípios de fluxo; fatia vertical com UI no bloco |
| **Designer** | Contrato cita função núcleo, shell 840px, estados e anti-padrões |
| **Developer** | Tema compartilhado + componentes antes de proliferar telas ad hoc |
| **Reviewer** | Checklist em `~/.cursor/guards/ux-produto.md`; ALTO conforme §8 atualizado em `padroes-projeto` |

## Referência implementada

App onde a filosofia foi refinada: [referencia-lista-mercado.md](referencia-lista-mercado.md) (Lista Mercado — verde, listas, compra). Serve de **exemplo**, não de obrigação de cor ou domínio.

## Rules relacionadas

- `~/.cursor/rules/04-layout-tela.mdc` — tom minimalista profissional
- `~/.cursor/rules/09-ui-produto-final.mdc` — shell e rotas finais
- `~/.cursor/rules/20-fluxo-ux-pessoa.mdc` — fluxo e hierarquia
- `~/.cursor/rules/21-sistema-visual-compartilhado.mdc` — tema e componentes