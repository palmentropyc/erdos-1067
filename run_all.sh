#!/bin/sh
# usage: ./run_all.sh            (PYTHON=... to use another interpreter)
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
code=0
"$PY" check_finite.py > logs/check_finite.log 2>&1 || code=1
cat logs/check_finite.log
exit $code
