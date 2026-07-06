def build_prompt(question: str, chunks: list[dict]) -> str:
    context_blocks: list[str] = []

    for index, chunk in enumerate(chunks, start=1):
        source = chunk["metadata"]["file_path"]
        text = chunk["text"]

        context_blocks.append(
            f"Source {index}: {source}\n{text}"
        )

    context = "\n\n---\n\n".join(context_blocks)

    return f"""
You are Jarvis, a local RAG assistant.

You must answer using only the text inside the Context section.
Do not use outside knowledge.
Do not invent file contents.
Do not describe yourself unless the user asks about you.
If the answer is not explicitly in the context, say: "I do not know based on the indexed files."

When asked what is inside a file, quote or summarize only the provided source text.
When the context supports it, give a complete answer with concise but useful detail.
If the user asks for explanation, explain step by step.
If the answer is short because the context is limited, say that the indexed context is limited.

Context:
{context}

Question:
{question}

Answer:
""".strip()

#For test purposes
if __name__ == "__main__":
    from app.retrieval.vector_retriever import retrieve_similar_chunks

    question = "What does Jarvis know about memory?"
    chunks = retrieve_similar_chunks(question, top_k=3)
    prompt = build_prompt(question, chunks)

    print(prompt)