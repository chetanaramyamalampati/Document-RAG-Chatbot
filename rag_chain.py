def answer_question(question: str, context_chunks: list[str]) -> str:
    """
    Basic placeholder. Replace with an LLM call using the retrieved context.
    """
    if not context_chunks:
        return "No relevant context found. Please index documents first."

    context = "\n\n".join(context_chunks)
    return (
        "LLM placeholder answer. Use the context below to generate a grounded response:\n\n"
        f"Question: {question}\n\n"
        f"Context:\n{context[:1500]}"
    )
