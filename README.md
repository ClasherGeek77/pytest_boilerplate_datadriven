# pytest_boilerplate_datadriven

## what it is

a starter project for data-driven API tests with Python, pytest and `requests`, where the test data is JSON. a test is written once; every row of a JSON file is one run of it, named after the row in the report. it ships with 4 tests and 4 JSON tables (25 runs) against a local copy of the reqres.in demo api.

- the rows live in `tests/json_files/<area>/*.json`, each file starts with an `_about` note that says what one row means
- a test that has an argument named like a table (`login_case`, `user_lookup`, ...) runs once per row, and the pytest id of the run is the row's `id`
- the mapping from argument name to JSON file is one dictionary, `TABLE_FILES` in `lib/tables.py`; one small hook in `conftest.py` does the parametrizing
- a new case is a new row, not new code
- the target is the reqres.in clone, http://localhost:40000/api: no internet, no rate limits, no daily quota

the layout of `lib/` follows https://github.com/ClasherGeek77/pytest_api_boilerplate.

## when to use it

use it when the same check has to run over many inputs (ids, credentials, pages, payloads) and you want the inputs and the expected answers to be readable and editable by someone who does not write Python.

not for:

- a first API suite with a plain layout: use https://github.com/ClasherGeek77/pytest_api_boilerplate (this repo is its data-driven sibling)
- browser tests: use https://github.com/ClasherGeek77/pytest_web_boilerplate
- load tests: use https://github.com/ClasherGeek77/locust_boilerplate

## what you need

| thing | version | where |
|---|---|---|
| Python | 3.8 (the line in `.python-version`, 3.8.2; any 3.8.x works, `first_setup.sh` refuses other lines) | https://www.python.org/downloads/ |
| the reqres.in clone | any commit, Python 3 standard library only | https://github.com/ClasherGeek77/reqresin_clone |
| git, bash | any | Mac and Linux; on Windows use WSL |

python packages (pytest 7.4.4, pytest-html 4.1.1, requests 2.31.0, urllib3 1.26.20; black and pylint for the style gate) are pinned in `requirements.txt` and `requirements-dev.txt` and installed by `first_setup.sh`.

## quick start

1. clone the target and this repo into the same folder. the suite looks for the clone next to this repo:

```bash
git clone https://github.com/ClasherGeek77/reqresin_clone.git
git clone https://github.com/ClasherGeek77/pytest_boilerplate_datadriven.git
cd pytest_boilerplate_datadriven
```

you do not have to start the clone: if nothing answers on `BASE_URL`, the test session starts `server.py` itself from `../reqresin_clone` and stops it after the run. to run it by hand instead: `cd ../reqresin_clone && python3 server.py`.

2. set up once, then run:

```bash
./first_setup.sh
./run_test.sh
```

you should see 25 passed and an html report in `reports/`.

## how it works

```
tests/json_files/auth/login_cases.json       the rows (what to send, what must come back)
lib/tables.py                                TABLE_FILES: argument name -> file + key; TABLES: the loaded rows
conftest.py                                  pytest_generate_tests: one run per row, id = row["id"]
tests/api/datadriven/test_login_cases.py     one test that asks for the argument `login_case`
```

the whole mechanism, from conftest.py:

```python
def pytest_generate_tests(metafunc):
    for argument_name, rows in TABLES.items():
        if argument_name in metafunc.fixturenames:
            metafunc.parametrize(argument_name, rows, ids=row_ids(rows))
```

and a test that uses it:

```python
def test_a_credentials_case_is_answered_as_the_row_says(login_case, api, assertion):
    call = getattr(api.auth_client, login_case["call"])
    response = call(login_case["credentials"])
    assertion.assert_status(response.status_code, login_case["expect_status"], f"body {response.body}")
```

the four tables:

| argument | file | one row is |
|---|---|---|
| `user_lookup` | `users/user_lookups.json` | a `GET /api/users/{id}` and the user (or the 404) it must give |
| `user_page` | `users/user_pages.json` | a `GET /api/users?page=N` and the count, first id and total pages it must give |
| `new_user` | `users/new_users.json` | a name and job to `POST /api/users`; the answer must echo them |
| `login_case` | `auth/login_cases.json` | a `login` or `register` call with the exact body, and the status, token or error it must give |

## how to add a row

open the JSON file and add one line. nothing else:

```json
{"id": "login with a short email", "call": "login", "credentials": {"email": "a@b.c", "password": "x"}, "expect_status": 200, "expect_token": true}
```

run it with `./run_test.sh tests/ -k short`. keep each `id` unique: pytest does not complain about a duplicate, it adds a number to the second one.

## how to add a table

1. write `tests/json_files/<area>/<name>.json` with an `_about` note and a list of rows, each with a unique `id`
2. add one line to `TABLE_FILES` in `lib/tables.py`
3. ask for the argument in a test file under `tests/`

## code style

readable over short, enforced by `./run_pylint.sh` (black plus pylint rules of this project): no one-line conditional, no lambda, one `for` and no `if` in a comprehension, one statement per line, 120 columns, tests use fixtures. the rules and the reasons are in `docs/CODE-STYLE.md`.

## files

| file | what it is |
|---|---|
| `run_test.sh` | runs the tests, the settings are at its top |
| `first_setup.sh` | makes `.venv` and installs the packages |
| `run_pylint.sh` | the style gate |
| `test.env` | `BASE_URL`, `API_TIMEOUT`, `REQRESIN_CLONE_DIR` |
| `lib/` | assertion helper, http client, one client per area, endpoints, table loader |
| `pylint_plugins/` | the project's own pylint rules |
| `docs/CODE-STYLE.md` | the code style rules |
