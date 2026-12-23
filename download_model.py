from huggingface_hub import hf_hub_download

model_path = hf_hub_download(
    repo_id="bartowski/SmolLM2-360M-Instruct-GGUF",
    filename="SmolLM2-360M-Instruct-f16.gguf",
    local_dir="models"
)

print("Model downloaded successfully")
print(model_path)