import ollama

response = ollama.chat(
    model="qwen3:14b",
    messages=[
        {
            "role": "user",
            "content": "Hello! Give me a short introduction about yourself."
        }
    ]
)

print(response["message"]["content"])
