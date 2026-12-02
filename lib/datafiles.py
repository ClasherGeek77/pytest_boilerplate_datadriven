"""The reader of the data files. Every file in tests/json_files/ is JSON with an `_about` note that says what one row
means, and one list of rows under a name. The rows are plain dictionaries: this module only opens the file, and
lib/tables.py names the lists."""

import json
import os

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_DIR, "tests", "json_files")


def load_json(name):
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as handle:
        return json.load(handle)


def load_rows(name, key):
    return load_json(name)[key]
