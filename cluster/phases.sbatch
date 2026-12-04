#!/bin/bash
# Several steps in turn on one GPU, so that a busy queue is waited for only once.
# The steps are the lines of ~/a4a/phases/$TAG.queue, which may be appended while the job runs:
#   serve <command>   runs in the background until ~/a4a/phases/$TAG.stop appears (the file is then removed)
#   run <command>     runs to its end
#   end               ends the job
# With every line done, the job waits for the next one.
#   cd ~/a4a && sbatch --export=ALL,TAG=g phases.sbatch
#SBATCH --job-name=a4a-phases
#SBATCH --account=gratis
#SBATCH --qos=job_gratis
#SBATCH --partition=gpu
#SBATCH --gres=gpu:h100:1
#SBATCH --cpus-per-task=8
#SBATCH --nodes=1
#SBATCH --mem=88G
#SBATCH --time=10:00:00
#SBATCH --output=%x-%j.out

set -u
DIR="$HOME/a4a/phases"; QUEUE="$DIR/$TAG.queue"; STOP="$DIR/$TAG.stop"
echo "node=$(hostname) tag=$TAG start=$(date -Is)"
nvidia-smi --query-gpu=name,memory.total --format=csv
done_lines=0
while true; do
  if [ "$(wc -l < "$QUEUE")" -le "$done_lines" ]; then sleep 10; continue; fi
  done_lines=$((done_lines + 1))
  line=$(sed -n "${done_lines}p" "$QUEUE")
  kind=${line%% *}; command=${line#* }
  echo "== step $done_lines ($kind) $(date -Is): $command"
  case "$kind" in
    end) echo "== end $(date -Is)"; exit 0 ;;
    run) bash -c "$command"; echo "== step $done_lines exit=$? $(date -Is)" ;;
    serve)
      rm -f "$STOP"
      setsid bash -c "$command" & pid=$!
      while kill -0 "$pid" 2>/dev/null && [ ! -f "$STOP" ]; do sleep 5; done
      kill -TERM -- "-$pid" 2>/dev/null
      for _ in $(seq 60); do kill -0 "$pid" 2>/dev/null || break; sleep 2; done
      kill -KILL -- "-$pid" 2>/dev/null
      rm -f "$STOP"; sleep 10
      echo "== step $done_lines stopped $(date -Is)"; nvidia-smi --query-gpu=memory.used --format=csv ;;
    *) echo "== unknown step: $line" ;;
  esac
done
