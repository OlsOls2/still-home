#!/bin/bash
# Live sweep with the simulated user (r15 harness v2). Usage: ./sweep2.sh LABEL [SKILL_DIR] [REPS] [MODELS]
# MODELS: space-separated model:ctx pairs (default "gpt-4.1-mini:32000 gpt-4o-mini:16000"). Runs go to runs/LABEL/<scenario>-<model>-<ctx>-r<k>/.
# 12 runs at a time. Synthetic only: nothing here runs on a NAS.
cd /workspace/work/ugreen/harness
LABEL=$1; SKILL=${2:-../build-v320/home-inventory-claim-pack}; REPS=${3:-2}; MODELS=${4:-"gpt-4.1-mini:32000 gpt-4o-mini:16000"}
mkdir -p runs/$LABEL; : > runs/$LABEL/status.txt
jobs=()
for rep in $(seq 1 $REPS); do for mc in $MODELS; do m=${mc%%:*}; c=${mc##*:}
  for s in tonight burglary fire thin-full receipts-only injection; do jobs+=("$s $m $c $rep"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 12 -L 1 bash -c 'n=runs/'$LABEL'/$0-$1-$2-r$3; python3 -u run.py --scenario $0 --model $1 --ctx $2 --skill-dir '$SKILL' --out $n > $n.log 2>&1; echo "$0 $1 $2 r$3 exit $?" >> runs/'$LABEL'/status.txt'
echo DONE >> runs/$LABEL/status.txt
