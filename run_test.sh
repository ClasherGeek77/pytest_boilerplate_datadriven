#!/bin/bash
# run the tests without remembering any pytest syntax
#   ./run_test.sh                                          run what TEST_PATH says below
#   ./run_test.sh tests/api/datadriven/test_login_cases.py an argument replaces TEST_PATH
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
    echo "No .venv yet, run ./first_setup.sh once first"
    exit 1
fi

# base test path, edit this line to change what runs by default, variants:
#   TEST_PATH="tests/"                                                  everything (the default)
#   TEST_PATH="tests/api/datadriven/test_login_cases.py"           one file
#   TEST_PATH="tests/ -k 'login and without'"                      rows whose id matches
TEST_PATH="tests/"

set -a
[ -f test.env ] && source test.env
set +a

REPORT="reports/report_$(date +%Y-%m-%d_%H-%M-%S).html"
mkdir -p reports

if [ "$#" -gt 0 ]; then
    eval "exec .venv/bin/python -m pytest \"\$@\" --html=$REPORT"
fi
eval "exec .venv/bin/python -m pytest $TEST_PATH --html=$REPORT"
