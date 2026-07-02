from app.config.settings import settings
from app.indexing.embedder import embed_text
from app.indexing.vector_store import get_collection


def retrieve_similar_chunks(query: str, top_k: int | None = None) -> list[dict]:
    collection = get_collection()

    if collection.count() == 0:
        return []

    query_embedding = embed_text(query)
    number_of_results = top_k or settings.default_top_k

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=number_of_results,
        include=["documents", "metadatas", "distances"],
    )

    retrieved_chunks: list[dict] = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for document, metadata, distance in zip(documents, metadatas, distances):
        retrieved_chunks.append(
            {
                "text": document,
                "metadata": metadata,
                "distance": distance,
            }
        )

    return retrieved_chunks


if __name__ == "__main__":
    query = "What does Jarvis know about memory?"
    chunks = retrieve_similar_chunks(query, top_k=3)

    print(f"Retrieved {len(chunks)} chunks")

    for chunk in chunks:
        print("---")
        print(f"Distance: {chunk['distance']}")
        print(f"Source: {chunk['metadata']['file_path']}")
        print(chunk["text"])
