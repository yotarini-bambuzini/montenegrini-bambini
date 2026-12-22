# montenegrini-bambini

Agente para encontrar livros na internet com bons preços, stock e entrega para Portugal.

## Regras

- Calcula o total como preço do livro mais portes.
- Exclui offers acima de 70 EUR.
- Prioriza totais abaixo de 25 EUR.
- Mostra offers acima de 50 EUR e até 70 EUR apenas como última alternativa.
- Só apresenta offers com stock explícito e entrega para Portugal.
- Não executa compras nem transações.

## Desenvolvimento

Define `MISTRAL_API_KEY` no ambiente ou num ficheiro `.env` git-ignored e executa:

```bash
uv sync --frozen
uv run agents info
uv run agents chat
```

O deploy gerido constrói o commit enviado para o GitHub:

```bash
git push -u origin vibe/livros-bons-precos-068f00
uv run agents deploy
```
