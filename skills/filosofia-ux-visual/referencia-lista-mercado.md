# Referência — Lista Mercado

Implementação de referência da filosofia (app Flutter local, sem login). **Não** copiar domínio ou paleta em outros produtos; copiar **estrutura de decisão**.

## Onde ler no repositório do app

| Artefato | Conteúdo |
|----------|----------|
| `.cursor/context/projeto.md` | Função núcleo (listas-modelo), drawer, onboarding por apelido, verde e branco |
| `.cursor/tecnico/unidades-implementacao/IU-001-ui.md` | Contrato inicial de fluxo e hierarquia |
| `.cursor/tecnico/ui/IU-004-ui.md` | Design system alvo, shell 840px, componentes, wireframes |

## Mapeamento filosofia → app

| Princípio | Como apareceu |
|-----------|----------------|
| Função núcleo na frente | Home = **Listas**; compra e histórico derivam do modelo |
| Onboarding leve | Apelido na primeira abertura; sem drawer |
| Shell 840px | Drawer mobile; nav fixa + conteúdo ~640px em largo |
| Sessão visível | “Compra em andamento” no drawer e banner na home |
| Uma primária | Nova lista / Adicionar item / Concluir compra por rota |
| EmptyState + CTA | Vazios de lista, modelo, mercados com copy de produto |
| Tema completo | Redesign IU-004: tokens em `app_theme`, não só AppBar |
| Config agrupada | Preferências em card; cadastros (mercados) em seção |

## Paleta (só deste app)

Primário `#2E7D32`, escuro `#1B5E20`, superfície `#F5FBF7`, container `#E8F5E9`. Outros apps documentam tokens próprios no contrato visual.