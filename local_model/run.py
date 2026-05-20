
from llama_cpp import Llama

MODEL_PATH = "model/qwen2.5-0.5b-instruct-q4_k_m.gguf"

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    n_threads=8,
    verbose=False
)

print("\nQwen Local AI Ready!\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    prompt = f"""
You are a helpful educational AI assistant.

User:
{user_input}

Assistant:
"""

    output = llm(
        prompt,
        max_tokens=256,
        temperature=0.7,
        top_p=0.9,
        stop=["User:", "</s>"]
    )

    response = output["choices"][0]["text"].strip()

    print("\nAI:", response)
    print()
