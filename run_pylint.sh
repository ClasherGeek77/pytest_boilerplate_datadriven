#!/usr/bin/env bash
# The style gate: black (one layout for every file) and pylint with the project's own rules (pylint_plugins/, .pylintrc,
# docs/CODE-STYLE.md). Readable over short: no one-line conditional, no lambda, no clever comprehension, one statement
# per line, 120 characters, tests use fixtures.
# Nothing to pass on the command line: edit the setting below, save, run ./run_pylint.sh. Needs requirements-dev.txt.
set -euo pipefail
cd "$(dirname "$0")"

# ---------------------------------------------------------------- settings
TARGETS="lib tests pylint_plugins conftest.py"   # what is checked: folders or files, separated by spaces
# -------------------------------------------------------------------------

if [ -x .venv/bin/python ]; then PY=.venv/bin/python; else PY=python3; fi
"$PY" -m black --check --quiet $TARGETS
PYTHONPATH=. exec "$PY" -m pylint --rcfile=.pylintrc $TARGETS
