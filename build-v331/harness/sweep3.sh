#!/bin/bash
# r16 sweep (background-safe): ./sweep3.sh LABEL SKILL_DIR REPS "MODELS" "SCENARIOS"; scorer copy from $HARNESS_SYN. Synthetic only.
cd /workspace/work/ugreen/harness
LABEL=$1; SKILL=$2; REPS=${3:-1}; MODELS=${4:-"gpt-4.1-mini:32000 gpt-4o-mini:16000"}; SCEN=${5:-"tonight burglary fire thin-full receipts-only injection"}
mkdir -p runs/$LABEL; : > runs/$LABEL/status.txt
jobs=()
for rep in $(seq 1 $REPS); do for mc in $MODELS; do m=${mc%%:*}; c=${mc##*:}
  for s in $SCEN; do jobs+=("$s $m $c $rep"); done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 12 -L 1 bash -c 'n=runs/'$LABEL'/$0-$1-$2-r$3; python3 -u run.py --scenario $0 --model $1 --ctx $2 --skill-dir '$SKILL' --out $n > $n.log 2>&1; echo "$0 $1 $2 r$3 exit $?" >> runs/'$LABEL'/status.txt'
echo DONE >> runs/$LABEL/status.txt
