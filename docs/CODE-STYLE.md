# Code style: readable over short

**Permanent rule.** Write the longer form that a person can read top to bottom, not the shorter form that has to be decoded. Fewer lines is never a reason. A junior must be able to read every line aloud and understand it.

The rule is enforced: `./run_pylint.sh` (black and pylint with the project's own rules, see the end of this page) fails on the patterns below.

## The rules, with the preferred form

### 1. No one-line conditional (`a if x else b`). Write the `if` / `else`.

```python
# not this
return 1 if x == 1 else 0

# this
if x == 1:
    return 1
else:
    return 0
```

### 2. No `lambda`. Write a named `def`: the name says what it does.

```python
# not this
rows.sort(key=lambda row: row.label)

# this
def label_of(row):
    return row.label

rows.sort(key=label_of)
```

### 3. A comprehension has one `for` and no `if`. Anything more is a loop.

```python
# not this
names = [route.id for route in routes if route.api and route.in_app]

# this
names = []
for route in routes:
    if route.api and route.in_app:
        names.append(route.id)
```

### 4. One statement per line. No `if x: return`, no `a = 1; b = 2`.

```python
# not this
if not found: return None

# this
if not found:
    return None
```

### 5. A line is at most 120 characters. Break a long call into named steps.

```python
# not this
body = api.users_client.list_users(user_page["page"]).expect(200).body["data"][0]["id"]

# this
response = api.users_client.list_users(user_page["page"])
response.expect(200)
users = response.body["data"]
first_id = users[0]["id"]
```

The layout itself is `black` with `--line-length 120` (`pyproject.toml`): nobody formats by hand.

### 6. A test asks for fixtures; it imports nothing from `lib` or `tests`.

The clients, the assertion helper and the rows reach a test as fixtures or as arguments named like a table (`api`, `assertion`, `login_case` ...), built in `conftest.py` and `lib/tables.py`. Not checked: `conftest.py`, which builds the fixtures.

```python
# not this
from lib.api.clients import AuthClient

def test_x():
    AuthClient().login({"email": "a@b.c"})

# this
def test_x(api):
    api.auth_client.login({"email": "a@b.c"})
```

## Guidance (not checked by a test, still the rule)

- Name an intermediate value instead of nesting calls more than two deep.
- Prefer an early `return` for the unusual case (a guard clause) over a deep `if` pyramid.
- Say what a boolean means with a name: `is_logged_in = ...`, not a chain of `and` / `or` in the middle of a call.
- A comment says why, never what. If a line needs a comment to say what it does, split it into named steps.
- Short names only for short loops (`row`, `i`); anything that lives longer gets a full word.

## Where this is checked

```
./run_pylint.sh
```

It runs `black --check` (the layout) and `pylint` with the project's own rules in `pylint_plugins/` (one small checker per rule family) and `.pylintrc`:

| Rule | Message |
|---|---|
| 1 | `no-conditional-expression` |
| 2 | `no-lambda` |
| 3 | `simple-comprehension-only` |
| 4 | `multiple-statements` (built in) |
| 5 | `line-too-long` (built in, 120) |
| 6 | `tests-must-use-fixtures` |

Review covers the guidance above, which no tool checks.

**A new rule?** Add a checker class in `pylint_plugins/`, register it in `pylint_plugins/__init__.py`, enable its message in `.pylintrc`, add a row above. Every instruction about how to write code in this repository belongs here as a rule.
