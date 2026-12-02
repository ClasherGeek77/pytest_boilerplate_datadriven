"""The tables of rows. The name on the left is the argument a test asks for: a test that has an argument called
`login_case` runs once per row of the login table, and the pytest id of each run is the row's `id` (conftest.py,
`pytest_generate_tests`). To add a table: write the JSON file, add one line here, ask for it in a test."""

from lib.datafiles import load_rows

# argument name -> (json file under tests/json_files, the key of the row list in that file)
TABLE_FILES = {
    "user_lookup": ("users/user_lookups.json", "lookups"),
    "user_page": ("users/user_pages.json", "pages"),
    "new_user": ("users/new_users.json", "users"),
    "login_case": ("auth/login_cases.json", "cases"),
}


def load_tables():
    tables = {}
    for argument_name, (file_name, key) in TABLE_FILES.items():
        tables[argument_name] = load_rows(file_name, key)
    return tables


def row_ids(rows):
    ids = []
    for row in rows:
        ids.append(row["id"])
    return ids


TABLES = load_tables()
