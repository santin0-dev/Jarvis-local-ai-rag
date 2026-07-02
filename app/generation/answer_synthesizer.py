import requests

from app.config.settings import settings

def generate_answer(prompt: str) -> str:
  response = requests.post(
    f"{settings.ollama_base_url}/api/generate",
    json={
      "model": settings.generation_model,
      "prompt": prompt,
      "stream": False
    },
    timeout=120,
  )

  response.raise_for_status()

  data = response.json()
  return data["response"]

if __name__ == "__main__":
  from app.generation.prompt_builder import build_prompt
  from app.retrieval.vector_retriever import retrieve_similar_chunks

  question = "What does Jarvis know about memory?"
  chunks = retrieve_similar_chunks(question, top_k = 3)
  prompt = build_prompt(question, chunks)
  answer = generate_answer(prompt)

  print(answer)