
import tkinter as tk
from llama_cpp import Llama

MODEL_PATH = "model/qwen2.5-0.5b-instruct-q4_k_m.gguf"

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    n_threads=8,
    verbose=False
)

def ask_ai():

    user_input = entry.get()

    prompt = f"""
You are a helpful educational AI assistant.

User:
{user_input}

Assistant:
"""

    output = llm(
        prompt,
        max_tokens=128,
        temperature=0.7
    )

    response = output["choices"][0]["text"].strip()

    result.delete("1.0", tk.END)
    result.insert(tk.END, response)

app = tk.Tk()
app.title("Qwen Educational AI")

entry = tk.Entry(app, width=80)
entry.pack(pady=10)

button = tk.Button(app, text="Ask AI", command=ask_ai)
button.pack()

result = tk.Text(app, height=20, width=90)
result.pack(pady=10)

app.mainloop()
