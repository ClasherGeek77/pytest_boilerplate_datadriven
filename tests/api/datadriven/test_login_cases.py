"""POST /api/login and /api/register. One test, one table: tests/json_files/auth/login_cases.json. The row says which
call to make, the exact body to send and what must come back, so a missing field or a blank one is a row."""

import pytest

pytestmark = pytest.mark.api


def test_a_credentials_case_is_answered_as_the_row_says(login_case, api, assertion):
    call = getattr(api.auth_client, login_case["call"])
    response = call(login_case["credentials"])

    assertion.assert_status(response.status_code, login_case["expect_status"], f"body {response.body}")
    if login_case.get("expect_token"):
        assertion.assert_not_empty(response.body["token"], label="token")
    if "expect_error" in login_case:
        assertion.assert_equal(response.body["error"], login_case["expect_error"], label="error message")
