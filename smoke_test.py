from litellm import completion

r = completion(
    model="ollama/llama3.2:3b",
    messages=[{"role": "user", "content": "Say hello in five words."}],
)
print("ollama/llama3.2:3b →", r.choices[0].message.content)