from llama_cpp import Llama

model = Llama(
    model_path="models/SmolLM2-360M-Instruct-f16.gguf",
    n_ctx=512,
    n_threads=4,
    n_gpu_layers=0,
    verbose=False
)

while True:

    prompt = input("\nEnter your prompt: ")

    if prompt.lower() == "exit":
        break

    model.reset()

    response = model.create_chat_completion(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=64,
        temperature=0
    )

    answer = response["choices"][0]["message"]["content"]

    print("Model:", answer)

model.close()