# Sensores — arquitetura limpa e hexagonal

Foco: **impedir regressão estrutural**, não estilo nem cobertura 100%.

## O que bloqueia (ALTO no reviewer)

- Domínio importando framework web, JPA, HTTP client, SDK de terceiro, UI.
- Caso de uso instanciando adaptador concreto em vez de porta.
- Módulo de aplicação dependendo de infra “de baixo” sem porta.
- FK ou agregado acoplando bounded contexts quando o projeto já proíbe (rule `14-banco-esquema-unico` + ADR local).

## O que é sugestão (não bloquear por ferramenta)

- Nome de pacote fora do padrão se o diff não cruza camada.
- “Complexidade cognitiva” Sonar sem risco real.
- Duplicação em DTO de borda.

## Ferramentas

| Ferramenta | Uso enxuto | Evitar falso positivo |
|------------|------------|------------------------|
| **ArchUnit** | 3–8 regras estáveis no `test`, não dezenas | `allowDependency` só para módulos legados documentados em ADR; regras por pacote raiz do projeto |
| **Pacotes / eslint boundaries** | `import/no-restricted-paths` só entre `domain`, `application`, `infrastructure` | Não restringir testes e `config` |
| **Spring Modulith / structurizr** | Só se já no projeto; não introduzir só para scan |

### Exemplo de regras ArchUnit (Java) — espírito

- `classes().that().resideInAPackage("..domain..").should().onlyDependOnClassesThat().resideInAnyPackage("..domain..", "java..")`
- Adaptadores em `..infrastructure..` ou `..adapter..`; portas em `..domain..` ou `..application..`

Ajuste pacotes ao projeto; não copiar string sem ler a árvore real.

### Comandos típicos na IU (rápidos)

```bash
./mvnw -q test -Dtest='*Arch*' -DfailIfNoTests=false
```

```bash
npm test -- --testPathPattern=architecture
```

Só inclua na IU se o bloco **criar pacote, módulo ou dependência nova**.

## Architect

- ADR quando aceitar exceção temporária; ArchUnit com `.freeze` opcional para não falhar em dívida antiga.
- **Funções por ciclo:** um bloco não exige ArchUnit de módulos inteiros se só alterou um caso de uso isolado — restrinja `-Dtest` ao subpacote.

## Tester

- Prefira um teste ArchUnit por **invariante** (ex.: “domínio não referencia `org.springframework`”) em vez de catálogo Sonar.
- RED: teste de regra de negócio no tester; ArchUnit pode ser adicionado pelo developer no mesmo bloco se a IU listar — não duplicar a mesma asserção em dez testes.

## Developer

- Corrigir violação movendo código ou introduzindo porta — não `@SuppressWarnings` em massa.
- Se a regra ArchUnit falhar em código legado fora do bloco, estreite a regra ou marque `BLOQUEADO` para architect (não desligar a suíte inteira).

## Reviewer

- ALTO se o diff **introduz** dependência proibida ou pula porta onde já existia padrão.
- Não exigir refactor hexagonal de arquivo pré-existente fora do escopo da IU.