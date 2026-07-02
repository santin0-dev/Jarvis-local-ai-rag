import logging
from sentence_transformers import SentenceTransformer

from app.config.settings import settings


#Just to remove the warning, you are sending unauthenticated requests 
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)
logging.getLogger("sentence_transformers").setLevel(logging.ERROR)





_model: SentenceTransformer | None = None

def get_embedding_model() -> SentenceTransformer:
  global _model

  if _model is None:
    _model = SentenceTransformer(settings.embedding_model_name)

  return _model

def embed_text(text: str) -> list[float]:
  model = get_embedding_model()
  embedding = model.encode(text)

  return embedding.tolist()

def embed_texts(texts: list[str]) -> list[list[float]]:
  model = get_embedding_model()
  embeddings = model.encode(texts)

  return embeddings.tolist()

#For testing purposes
if __name__ == "__main__":
    embedding = embed_text("Jarvis is learning how to remember local files.")

    print(f"Embedding dimensions: {len(embedding)}")
    print(embedding[:10])