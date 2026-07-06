import typer

from app.generation.answer_synthesizer import generate_answer
from app.generation.prompt_builder import build_prompt
from app.indexing.index_manager import rebuild_index, reset_index ,run_indexing
from app.retrieval.vector_retriever import retrieve_similar_chunks

app = typer.Typer()

@app.command()
def index() -> None:
  run_indexing()

@app.command()
def ask(question: str) -> None:
  chunks = retrieve_similar_chunks(question)

  if not chunks:
    print("Jarvis: I do not have any indexed vectors yet. Run `python -m app.cli.main index` first.")
    return

  prompt = build_prompt(question, chunks)
  answer = generate_answer(prompt)

  print(answer)

@app.command()
def chat() -> None:
  print("Jarvis: At your service, Peter. \nType 'Jarvis end call' or 'exit' to stop")

  exit_commands = {
    "exit",
    "quit",
    "q",
    "bye",
    "stop",
    "end",
    "end call",
    "jarvis end call",
    "jarvis stop",
    "jarvis shutdown",
  }

  while True:
    question = input("\nPeter: ").strip()
    normalized_question = question.lower().strip().rstrip(".!")
    if normalized_question in exit_commands:
      print("Jarvis: Right away, Sir.")
      break
    
    if not question:
      continue

    chunks = retrieve_similar_chunks(question)

    if not chunks:
      print("\nJarvis: I do not have any indexed vectors yet. Run `python -m app.cli.main index` first.")
      continue

    prompt = build_prompt(question, chunks)
    answer = generate_answer(prompt)

    print(f"\n=====Jarvis=====: {answer}")

@app.command()
def reset() -> None:
    reset_index()

@app.command()
def rebuild() -> None:
    rebuild_index()

@app.command()
def voice() -> None:
    from app.voice.speech_to_text import listen_for_speech

    question = listen_for_speech()
    print(f"Peter: {question}")

    chunks = retrieve_similar_chunks(question)
    prompt = build_prompt(question, chunks)
    answer = generate_answer(prompt)

    print(f"\nJarvis: {answer}")

#For test purposes
if __name__ == "__main__":
  app()
