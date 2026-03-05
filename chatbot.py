import ollama

MODEL = "llama3:8b"

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Provide clear explanations and helpful answers.
"""

print("\nLocal Chatbot (Llama3)")
print("Type 'exit' to quit\n")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:

    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    messages.append(
        {"role": "user", "content": user_input}
    )

    try:
        response = ollama.chat(
            model=MODEL,
            messages=messages
        )

        reply = response["message"]["content"]

        print("\nAssistant:\n")
        print(reply)
        print()

        messages.append(
            {"role": "assistant", "content": reply}
        )

    except Exception as e:
        print("\nError connecting to Ollama")
        print("Make sure Ollama is running: ollama serve")
        print(e)