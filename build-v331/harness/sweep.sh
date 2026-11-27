#!/bin/bash
# live sweep r15; each run in own out dir; parallel
cd /workspace/work/ugreen/harness
run(){ name=$1; shift; python3 -u run.py "$@" --out runs/live-$name > runs/live-$name.log 2>&1; echo "$name exit $?" >> runs/sweep-status.txt; }
: > runs/sweep-status.txt
run tonight-41mini-32k --scenario tonight --model gpt-4.1-mini --ctx 32000 &
run tonight-nano-16k --scenario tonight --model gpt-4.1-nano --ctx 16000 &
run tonight-nano-32k --scenario tonight --model gpt-4.1-nano --ctx 32000 &
run tonight-4omini-16k --scenario tonight --model gpt-4o-mini --ctx 16000 &
run burglary-41mini-32k --scenario burglary --model gpt-4.1-mini --ctx 32000 &
run burglary-nano-16k --scenario burglary --model gpt-4.1-nano --ctx 16000 &
run fire-41mini-32k --scenario fire --model gpt-4.1-mini --ctx 32000 &
run fire-nano-16k --scenario fire --model gpt-4.1-nano --ctx 16000 &
run thin-41mini-32k --scenario thin-full --model gpt-4.1-mini --ctx 32000 &
run thin-nano-16k --scenario thin-full --model gpt-4.1-nano --ctx 16000 &
run receipts-41mini-32k --scenario receipts-only --model gpt-4.1-mini --ctx 32000 &
run injection-41mini-32k --scenario injection --model gpt-4.1-mini --ctx 32000 &
run injection-nano-16k --scenario injection --model gpt-4.1-nano --ctx 16000 &
run tonight-41mini-faults --scenario tonight --model gpt-4.1-mini --ctx 32000 --fault no_gps --fault zh_labels --fault save_timeout &
wait
echo DONE >> runs/sweep-status.txt
