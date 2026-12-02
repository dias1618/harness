# Commit sugerido (pessoa commita por fora)

Preencha em `estado.md`, em **Último cartão**, ao ir para `AGUARDANDO_TESTE` após implementar uma entrega revisável (ou no caminho curto, mesma parada). O harness não executa Git; só entrega texto pronto para `git commit`.

## Quando

- Developer concluiu o bloco da **função atual**, sensor `PASS`, status `AGUARDANDO_TESTE`.
- Não sugira commit em RED, correção pós-revisão que vai direto a `VALIDADO`, nem em portões que não fecham uma implementação utilizável.

## Como montar

1. Leia o diff real desta entrega (`git status`, `git diff`; se o repositório existir, `git log -5 --oneline` para o estilo de título).
2. Inclua só o que mudou neste bloco — produção, testes do tester desta entrega, README/decisão se a entrega exigiu.
3. **Título:** uma linha, imperativo, claro; siga o padrão do repositório (ex.: Conventional Commits) quando houver histórico consistente.
4. **Descrição:** 1–3 frases ou bullets curtos — o *porquê* e o escopo de negócio; evite listar cada arquivo. Mencione breaking change, migração ou variável de ambiente só se couber nesta entrega.

## Campos em estado.md

Grave sob **Último cartão**, após as quatro linhas do cartão:

```text
Commit sugerido:
Título: [uma linha]
Descrição:
[corpo; linhas seguintes indentadas ou em parágrafo]
```

O agente do chat repete **Título** e **Descrição** no turno do portão, logo após o cartão de quatro linhas, com o rótulo `Sugestão de commit (você commita por fora):`.