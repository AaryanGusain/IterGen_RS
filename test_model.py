import torch
from llama_cpp import Llama

# Set the path to your downloaded model file
model_path = "codellama-7b-instruct.Q4_K_M.gguf" 

# --- Verification Step: Check for GPU ---
if not torch.cuda.is_available():
    print("CUDA not available. Please check your NVIDIA drivers and CUDA toolkit installation.")
    exit()
else:
    print("CUDA is available! Your GPU is ready.")

# --- Loading the Model ---
try:
    # `n_gpu_layers=-1` offloads all layers to the GPU
    # You may need to adjust n_ctx if you have very long prompts
    llm = Llama(model_path=model_path, n_ctx=2048, n_gpu_layers=-1, verbose=False)
    print(f"Model {model_path} loaded successfully!")
    
    # --- Test Generation ---
    # This is a simple prompt to see if the model generates a response
    prompt = "Q: What is the capital of France? A:"
    
    output = llm(prompt, max_tokens=100, stop=["Q:", "\n"], echo=True)
    
    print("\n--- Model Output ---")
    print(output['choices'][0]['text'])

except Exception as e:
    print(f"An error occurred while loading the model: {e}")