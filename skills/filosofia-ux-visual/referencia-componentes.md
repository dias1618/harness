# Componentes e contrato — padrões reutilizáveis

Nomes são **sugestão**; o importante é o comportamento e a consistência entre telas.

## EmptyState

- Ícone ~48dp dentro de círculo ~96dp (`primaryContainer` ou equivalente)
- Título 16sp semibold
- Corpo 14sp neutro, uma linha
- No máximo um `FilledButton` / botão primário

## StickyActionBar

- Fundo de superfície + divisão superior ou sombra leve
- SafeArea inferior em mobile
- Um botão primário cheio; secundário outline opcional (ex.: nova vs continuar sessão)

## PageSectionHeader

- Rótulo 12sp caps ou semibold neutro (“Preferências”, “Itens”, “Cadastros”)
- Separa blocos dentro da mesma rota

## Cards de lista

- Título + meta em duas linhas + chevron ou ação única
- Evitar `ListTile` default sem estilo do tema
- Elevação **0** com borda `outlineVariant` **ou** sombra muito suave — **uma** regra no app

## Banner de sessão ativa

- Full-bleed abaixo da AppBar na home núcleo
- Texto + barra de progresso fina (2–4dp) + ação “Continuar”
- Superfície `primaryContainer`, não parecer alerta genérico

## Formulário em modal / sheet

- Título de seção dentro do formulário longo
- Em largura &gt; 600px: dialog ou bottom sheet largo, campos agrupados (identidade → quantidades → classificação)

## Template contrato

Copiar no `IU-*-ui.md`:

```markdown
## Fluxo (ordem da pessoa)
1. …

## Função na frente
…

## Shell
- Mobile: …
- Web ≥840px: …

## Ação principal por rota
| Rota | Ação |

## Tokens (marca deste produto)
| Token | Uso | Valor |

## Estados
…

## Não fazer
- Hub de engenharia / rotas de teste
- Configurações fictícias
- Login ou conta se o produto não exigir
- Sidebar fixa em largura de telefone
- Duplicar editar/excluir com swipe + ícones na mesma linha
```