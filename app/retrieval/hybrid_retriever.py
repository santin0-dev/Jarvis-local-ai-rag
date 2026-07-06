from app.config.settings import settings
from app.retrieval.keyword_retriever import retrieve_keyword_chunks
from app.retrieval.vector_retriever import retrieve_similar_chunks


def build_chunk_key(chunk: dict) -> str:
    metadata = chunk["metadata"]
    return f'{metadata["file_path"]}:{metadata["chunk_index"]}'


def retrieve_hybrid_chunks(query: str, top_k: int | None = None) -> list[dict]:
    number_of_results = top_k or settings.default_top_k

    vector_chunks = retrieve_similar_chunks(query, top_k=settings.candidate_k)
    keyword_chunks = retrieve_keyword_chunks(query, top_k=settings.candidate_k)

    merged_chunks: dict[str, dict] = {}

    for chunk in vector_chunks:
        key = build_chunk_key(chunk)
        merged_chunks[key] = {
            **chunk,
            "retrieval_sources": ["vector"],
        }

    for chunk in keyword_chunks:
        key = build_chunk_key(chunk)

        if key in merged_chunks:
            merged_chunks[key]["retrieval_sources"].append("keyword")
            merged_chunks[key]["keyword_score"] = chunk["score"]
        else:
            merged_chunks[key] = {
                **chunk,
                "retrieval_sources": ["keyword"],
                "keyword_score": chunk["score"],
            }

    ranked_chunks = sorted(
        merged_chunks.values(),
        key=lambda chunk: (
            0 if len(chunk["retrieval_sources"]) > 1 else 1,
            chunk.get("distance", 999),
            chunk.get("keyword_score", 999),
        ),
    )

    return ranked_chunks[:number_of_results]


if __name__ == "__main__":
    query = "test"
    chunks = retrieve_hybrid_chunks(query, top_k=5)

    print(f"Retrieved {len(chunks)} hybrid chunks")

    for chunk in chunks:
        print("---")
        print(f"Sources: {chunk['retrieval_sources']}")
        print(f"File: {chunk['metadata']['file_path']}")
        print(chunk["text"][:500])