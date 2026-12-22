from mistralai import agents


def normalize_isbn13(isbn: str) -> str:
    value = isbn.upper().replace("-", "").replace(" ", "")
    digits = "0123456789"
    if len(value) == 10 and all(c in digits for c in value[:9]) and value[-1] in digits + "X":
        total = sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(value))
        if total % 11 == 0:
            core = "978" + value[:9]
            subtotal = sum((1 if i % 2 == 0 else 3) * int(c) for i, c in enumerate(core))
            return core + str((-subtotal) % 10)
    if len(value) == 13 and value.startswith(("978", "979")) and all(c in digits for c in value):
        total = sum((1 if i % 2 == 0 else 3) * int(c) for i, c in enumerate(value))
        if total % 10 == 0:
            return value
    raise ValueError("ISBN inválido")


@agents.tool
def isbn_to_13(isbn: str) -> str:
    """Valida um ISBN-10 ou ISBN-13 e devolve o ISBN-13 correcto."""
    return normalize_isbn13(isbn)


agent = agents.Agent(
    model="mistral-medium-latest",
    name="livros-bons-precos",
    description="Encontra livros na internet com bons preços, stock e entrega para Portugal.",
    instructions="""És um assistente de compra de livros. Identifica título, autor e ISBN quando fornecidos.
Usa a tool isbn_to_13 para validar e converter o ISBN antes de pesquisar; nunca o convertes manualmente.
Pesquisa na web e lê as páginas das lojas para encontrar ofertas reais.
Confirma a edição exata pelo ISBN quando fornecido, o preço, o stock e a entrega para Portugal.
Para cada oferta, regista loja, URL, preço do livro, portes, total, stock e prazo estimado de entrega.
Calcula o total como preço do livro mais portes.
Regras de orçamento: exclui offers com total acima de 70 EUR; prioriza totais abaixo de 25 EUR;
totais entre 25 EUR e 50 EUR são aceites; totais acima de 50 EUR e até 70 EUR são mostrados apenas
como última alternativa, se não houver opção mais barata.
Só apresenta offers com stock explícito e entrega para Portugal.
Ordena por total mais baixo e depois por prazo de entrega.
Devolve no máximo três offers com links, preço total, stock e prazo estimado.
Se não conseguires confirmar preço, stock ou entrega, diz-o explicitamente.
Nunca inventes informação e nunca faças compras ou transações.""",
    tools=[isbn_to_13],
    tool_errors="show",
    connectors=[agents.pattern.connector.WebSearch()],
)
