import os
from groq import Groq

# Make sure GROQ_API_KEY is set in your environment variables:
# PowerShell: $env:GROQ_API_KEY="your_key_here"
# Bash/Mac/Linux: export GROQ_API_KEY="your_key_here"
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Set it in your terminal before running this script."
    )

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"

messages = [
    {
        "role": "system",
        "content": "You are a helpful, concise AI assistant.",
    }
]


def chat():
    print("LLM-backed Assistant (Groq)")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            print("Assistant: Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=512,
            )
            reply = response.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})
            print(f"\nAssistant: {reply}\n")
        except Exception as e:
            print(f"\nError: {e}\n")
            messages.pop()


if __name__ == "__main__":
    chat()
