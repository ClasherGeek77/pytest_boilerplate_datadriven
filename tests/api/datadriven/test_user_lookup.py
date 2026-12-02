"""GET /api/users/{id}. One test, one table: tests/json_files/users/user_lookups.json. A new user to look up is a new
row in that file, not a new test."""

import pytest

pytestmark = pytest.mark.api


def test_a_user_lookup_answers_what_the_row_says(user_lookup, api, assertion):
    response = api.users_client.get_user(user_lookup["user_id"])

    assertion.assert_status(response.status_code, user_lookup["expect_status"], f"body {response.body}")
    if user_lookup["expect_status"] == 200:
        user = response.body["data"]
        assertion.assert_equal(user["email"], user_lookup["email"], label="email")
        assertion.assert_equal(user["first_name"], user_lookup["first_name"], label="first name")
    else:
        assertion.assert_equal(response.body, {}, label="body of a user that does not exist")
