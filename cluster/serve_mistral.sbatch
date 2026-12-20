#!/bin/bash
# Serve a Mistral model with vLLM as an OpenAI-compatible endpoint (tool calling on), to score a second
# model family on the questions the Qwen3 models answered. Free gratis account.
# Default: Ministral 3 8B Instruct (2512, BF16 weights) on one RTX 4090, the size of Qwen3-8B.
# Mistral Small 3.2 (24B) on one H100, next to Qwen3-32B:
#   sbatch --gres=gpu:h100:1 --mem=88G --job-name=vllm-mistral-small \
#     --export=ALL,MODEL=mistralai/Mistral-Small-3.2-24B-Instruct-2506,NAME=mistral-small-24b,MAXLEN=32768 serve_mistral.sbatch
# If the gratis H100 quota is full: add --partition=gpu-invest --qos=job_gpu_preemptable.
# On an RTX 4090 the 8B model has room for about one full-length request at a time (18,192 tokens of KV cache).
# An A100 holds over twenty; only the preemptable queue gives one:
#   sbatch --partition=gpu-invest --qos=job_gpu_preemptable --gres=gpu:a100:1 serve_mistral.sbatch
# Run the harness with --no-template-options: with Mistral's tokenizer vLLM refuses the thinking switch.
# Download first, on the login node; vLLM reads Mistral's own three files:
#   HF_HOME=/storage/scratch/users/$USER/hf uvx --from huggingface_hub hf download <model> params.json consolidated.safetensors tekken.json
#SBATCH --job-name=vllm-ministral3-8b
#SBATCH --account=gratis
#SBATCH --qos=job_gratis
#SBATCH --partition=gpu
#SBATCH --gres=gpu:rtx4090:1
#SBATCH --cpus-per-task=8
#SBATCH --nodes=1
#SBATCH --mem=48G
#SBATCH --time=05:00:00
#SBATCH --output=%x-%j.out

set -euo pipefail
PORT="${PORT:-8000}"  # two servers on one node need different ports: sbatch --export=ALL,PORT=8001 ...
echo "node=$(hostname) port=$PORT start=$(date -Is)"
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
export HF_HOME="${HF_HOME:-/storage/scratch/users/$USER/hf}"
export HF_HUB_OFFLINE=1  # weights were downloaded on the login node
export VLLM_USE_FLASHINFER_SAMPLER=0  # its JIT build needs nvcc, which the GPU nodes lack
source "$HOME/envs/vllm/bin/activate"
# vLLM 0.32.0 builds the grammar of a tool call with a call that mistral_common 1.13 no longer accepts (a new
# required argument), so every request with tools fails. 1.12.0 is the last version that fits; it is installed
# once next to the environment and put in front of it:
#   uv pip install --python ~/envs/vllm/bin/python --no-deps --target ~/envs/mistral-common-1.12.0 mistral_common==1.12.0
export PYTHONPATH="$HOME/envs/mistral-common-1.12.0${PYTHONPATH:+:$PYTHONPATH}"
# The three "mistral" settings make vLLM use Mistral's tokenizer and tool-call format (mistral_common)
# instead of a chat template, as the model cards say.
exec vllm serve "${MODEL:-mistralai/Ministral-3-8B-Instruct-2512-BF16}" \
  --served-model-name "${NAME:-ministral3-8b}" \
  --host 0.0.0.0 --port "$PORT" \
  --api-key "$(cat "$HOME/.vllm_api_key")" \
  --max-model-len "${MAXLEN:-16384}" \
  --gpu-memory-utilization 0.92 \
  --tokenizer_mode mistral --config_format mistral --load_format mistral \
  --enable-auto-tool-choice --tool-call-parser mistral
