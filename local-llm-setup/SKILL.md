---
name: local-llm-setup
description: Choose hardware, models and tools to run open-source LLMs locally (Ollama, llama.cpp, LM Studio, vLLM) and size VRAM. Use when the user wants to run Gemma, Qwen, Mistral, DeepSeek, Llama or similar on their own machine.
---

# Local LLM setup

## Size the model to the memory
Rule of thumb: weights ≈ parameters (B) × bytes per weight. 4-bit quantization ≈ 0.55-0.65 GB per billion params; 8-bit ≈ 1.1 GB; FP16 = 2 GB. Add 1-4 GB for the KV cache/context and runtime. Example: a 14B model at Q4 needs ~9-10 GB; a 32B at Q4 ~20-22 GB (fits a 24 GB GPU with a short context). Quote these as estimates.

## Pick a runtime
| Need | Tool |
|---|---|
| Easiest start, REST API | **Ollama** (`ollama pull <model>`, `ollama run <model>`, API on `localhost:11434`) |
| GUI, model browser | **LM Studio** |
| Max control, CPU/GPU offload, GGUF | **llama.cpp** (`llama-server`) |
| Production throughput, batching | **vLLM** / SGLang (Linux + NVIDIA) |

## Pick a model by task
General chat/coding: Qwen, Llama, Gemma, Mistral families; reasoning: DeepSeek-R1 distills and Qwen reasoning variants; small/fast: ≤8B; coding: dedicated coder models. Always check the current model's license and latest release on its official page, since the landscape changes monthly.

## Steps
1. Ask GPU/VRAM, RAM, OS, task, latency needs.
2. Recommend 2-3 model + quantization options with estimated memory.
3. Give install + run commands, then a smoke test (`curl localhost:11434/api/generate …`).
4. Tune: context length, GPU layers, batch size; measure tokens/s and quality on the user's own prompts.
5. Security: bind to localhost, don't expose the port publicly without auth.
