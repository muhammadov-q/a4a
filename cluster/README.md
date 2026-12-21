# Serving a model on UBELIX

UBELIX is the University of Bern's HPC cluster. These steps serve Qwen3-8B with vLLM on one RTX 4090, on the free `gratis` account. GPU jobs run for at most 24 hours. If SSH times out, check that you're on the university network or VPN.

## Once, on the login node

```sh
python3 -m pip install --user uv
export PATH="$HOME/.local/bin:$PATH"

# --managed-python matters: the system Python has no Python.h, and vLLM's startup compile needs it
uv venv --managed-python --python 3.12 ~/envs/vllm
uv pip install --python ~/envs/vllm/bin/python vllm

mkdir -p /storage/scratch/users/$USER/hf ~/vllm
HF_HOME=/storage/scratch/users/$USER/hf uvx --from huggingface_hub hf download Qwen/Qwen3-8B
(umask 077; openssl rand -hex 24 > ~/.vllm_api_key)
```

## Each time

Copy `serve_qwen3_8b.sbatch` to `~/vllm/` on the cluster, then:

```sh
cd ~/vllm && sbatch serve_qwen3_8b.sbatch
squeue -u $USER   # shows the node once the job runs; the model takes a few minutes to load
```

From your own computer, open a tunnel to that node and run the model through it:

```sh
ssh -N -L 18000:<node>:8000 <your UBELIX login>
export OPENAI_API_KEY=<contents of ~/.vllm_api_key on the cluster>
# the endpoint is now http://127.0.0.1:18000/v1
```

## A code model for writing tools

``a4a generate`` gets better code from a code model. `serve_qwen3_coder.sbatch` serves Qwen3-Coder-30B on one H100. Download it first, as above, with `hf download Qwen/Qwen3-Coder-30B-A3B-Instruct`. It needs about 57 GB of scratch space. A good setup is two jobs and two tunnels: Qwen3-Coder writes the tools, and Qwen3-8B uses them.

```sh
ssh -N -L 18000:<RTX 4090 node>:8000 -L 18001:<H100 node>:8000 <your UBELIX login>
```

Cancel jobs when you finish: `scancel <job id>`.

## A general model for ToolGym

ToolGym's pipeline needs one model that writes text and also calls tools. `serve_qwen3_32b.sbatch` serves Qwen3-32B on one H100 (download: `hf download Qwen/Qwen3-32B`, 65 GB), with tool calling on. Thinking is off by default there, through a changed chat template, because ToolGym cannot switch it off per request.

The free H100 quota is shared by everyone on `gratis`. When it's full, `squeue` shows the reason `QOSGrpGRES` and the job waits. The top of the script shows two ways out: the preemptable partition (free, started within a minute on 11 November 2026, but it can be stopped at any time), or the 8B model on an RTX 4090.

## A model of a second family

`serve_mistral.sbatch` serves a Mistral model, so that the questions the Qwen3 models answered can be scored by another family: Ministral 3 8B Instruct by default, Mistral Small 3.2 (24B) with the settings named at the top of the script. It uses Mistral's own tokenizer and tool-call format, as the model cards say, so only three files are downloaded:

```sh
HF_HOME=/storage/scratch/users/$USER/hf uvx --from huggingface_hub hf download mistralai/Ministral-3-8B-Instruct-2512-BF16 params.json consolidated.safetensors tekken.json
uv pip install --python ~/envs/vllm/bin/python --no-deps --target ~/envs/mistral-common-1.12.0 mistral_common==1.12.0
```

Two things differ from the Qwen3 servers:

- **mistral_common 1.12.0 goes in front of the environment.** vLLM 0.32.0 builds the grammar of a tool call with a call that mistral_common 1.13 no longer accepts, so with 1.13 every request with tools fails (`get_lark_from_jinja() missing 1 required positional argument`). The script sets `PYTHONPATH`; the environment itself stays as it is.
- **The harness needs `--no-template-options`** (`run-model`, `corpus-benchmark`, `db-benchmark`). With Mistral's tokenizer, vLLM refuses a request that carries the thinking switch, and a refused request counts as a failed question.

On an RTX 4090 the 8B model in BF16 leaves room for 18,192 tokens of KV cache, about one full-length request, and a benchmark with three runs at once takes hours. An A100 (80 GB) holds 424,144 tokens. The gratis account gets no A100, the preemptable queue does:

```sh
sbatch --partition=gpu-invest --qos=job_gpu_preemptable --gres=gpu:a100:1 --export=ALL,PORT=8012 serve_mistral.sbatch
```

## Good to know

- `sbatch` refuses `--mem` without `--nodes`.
- One H100 allows at most 16 CPUs and 92,160 MB of RAM, so `--mem=96G` is refused.
- `VLLM_USE_FLASHINFER_SAMPLER=0` is needed: FlashInfer's sampler compiles itself on first use and needs `nvcc`, which the GPU nodes don't have.
- All H100s can be busy while RTX 4090s are free. On a 4090, Qwen3-8B leaves about 3.1 GiB for the KV cache: 22,672 tokens, or about 1.4 full-length requests at once.

## Training a small model

`train_sft.py` fine-tunes a small model with LoRA on the examples of `a4a train-data`; `serve_student.sbatch` serves the model and its adapters for `a4a corpus-benchmark`, `a4a db-benchmark` and `a4a train-compare`. Both run on one RTX 4090.

Once, on the login node:

```sh
uv venv --managed-python --python 3.12 ~/envs/train
uv pip install --python ~/envs/train/bin/python torch==2.13.0 transformers==5.19.0 peft accelerate  # torch and transformers as in ~/envs/vllm
HF_HOME=/storage/scratch/users/$USER/hf uvx --from huggingface_hub hf download Qwen/Qwen3-1.7B
mkdir -p ~/a4a /storage/scratch/users/$USER/a4a/data /storage/scratch/users/$USER/a4a/adapters
```

Each time, from your own computer, then on the cluster:

```sh
scp cluster/train_sft.py cluster/train_sft.sbatch cluster/serve_student.sbatch <your UBELIX login>:a4a/
scp out/training/sft1/train.jsonl <your UBELIX login>:/storage/scratch/users/<user>/a4a/data/sft1/

cd ~/a4a
python train_sft.py --check --data <data> --out x     # in ~/envs/train: renders every example, no GPU needed
sbatch --export=ALL,DATA=<data>,OUT=/storage/scratch/users/$USER/a4a/adapters/qwen3-1.7b-sft1 train_sft.sbatch
sbatch --export=ALL,PORT=8004,ADAPTERS="qwen3-1.7b-sft1=/storage/scratch/users/$USER/a4a/adapters/qwen3-1.7b-sft1" serve_student.sbatch
```

The server answers as `qwen3-1.7b` (the model before training) and as `qwen3-1.7b-sft1` (with the adapter). The adapter's `train_log.json` has the settings, the versions, the SHA-256 of the data and the loss of every step.

For the folds of `a4a train-data --folds 3`, train one adapter per fold and serve them together, up to four (`--max-loras 4`): `ADAPTERS="qwen3-1.7b-sft1=<path> qwen3-1.7b-sft1-f2=<path> qwen3-1.7b-sft1-f3=<path>"`. The `gratis` account allows two RTX 4090 jobs at once, so one server and one training job can run side by side; more training jobs wait in the queue.

### A student of another model family

The scripts take any chat model that vLLM serves with tool calling: `MODEL` and `NAME` for both jobs, `PARSER` for vLLM's tool-call parser (default `hermes`, which Qwen3 uses). `train_sft.py` reads the token the model stops at from the model's generation settings.

Phi-4-mini needs two files more, both in `cluster/`:

- `phi4_mini_tools.jinja`, a chat template in the format of the model card. The model's own template leaves out the tool list and the tool calls, so a student trained with it would learn empty turns. Training and serving get the same file.
- `phi4_mini_parser.py`, a parser for the calls the model writes, `<|tool_call|>[{"name": ..., "arguments": {...}}]<|/tool_call|>`. vLLM's own parser for this model (`phi4_mini_json`) reads `functools[...]` and ends a call at the first `]`, which Python code and SQL contain.

```sh
scp cluster/phi4_mini_tools.jinja cluster/phi4_mini_functools.jinja cluster/phi4_mini_parser.py <your UBELIX login>:a4a/
python train_sft.py --check --data <data> --out x --model microsoft/Phi-4-mini-instruct --chat-template phi4_mini_tools.jinja
sbatch --export=ALL,DATA=<data>,OUT=<adapters>/phi4-mini-sft1,MODEL=microsoft/Phi-4-mini-instruct,EXTRA="--chat-template $HOME/a4a/phi4_mini_tools.jinja" train_sft.sbatch
sbatch --export=ALL,PORT=8006,MODEL=microsoft/Phi-4-mini-instruct,NAME=phi4-mini,PARSER=phi4_mini_native,PLUGIN=$HOME/a4a/phi4_mini_parser.py,TEMPLATE=$HOME/a4a/phi4_mini_tools.jinja,ADAPTERS="phi4-mini-sft1=<adapters>/phi4-mini-sft1" serve_student.sbatch
```

The untrained Phi-4-mini makes no tool call in the format of its model card with our prompts, so it is also scored in the format vLLM ships for it: `phi4_mini_functools.jinja` is vLLM's template `examples/tool_chat_template_phi4_mini.jinja` at tag v0.32.0, unchanged (Apache License 2.0), and the parser `phi4_mini_functools` of the same file reads its calls. The adapters are not served this way: they were trained in the other format.

```sh
sbatch --export=ALL,PORT=8007,MODEL=microsoft/Phi-4-mini-instruct,NAME=phi4-mini-functools,PARSER=phi4_mini_functools,PLUGIN=$HOME/a4a/phi4_mini_parser.py,TEMPLATE=$HOME/a4a/phi4_mini_functools.jinja serve_student.sbatch
```

## Several steps in one GPU job

When the queue is long, `phases.sbatch` keeps one GPU and runs steps in turn, so the queue is waited for once. The steps are the lines of `~/a4a/phases/<tag>.queue`, which can be added while the job runs: `serve <command>` runs a server until `~/a4a/phases/<tag>.stop` appears, `run <command>` runs to its end, and `end` ends the job. The job scripts above work as commands, for example `serve bash $HOME/vllm/serve_qwen3_32b.sbatch`. It asks for one H100 on `gratis` for up to 10 hours; for a preemptable H100 add `--partition=gpu-invest --qos=job_gpu_preemptable`. The main README, "How many questions per table does the student need?", shows a full run.

