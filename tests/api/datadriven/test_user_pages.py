"""GET /api/users?page=N. One test, one table: tests/json_files/users/user_pages.json."""

import pytest

pytestmark = pytest.mark.api


def test_a_page_of_users_has_what_the_row_says(user_page, api, assertion):
    response = api.users_client.list_users(user_page["page"]).expect(200)

    body = response.body
    users = body["data"]
    assertion.assert_equal(body["page"], user_page["page"], label="page number")
    assertion.assert_equal(body["total_pages"], user_page["expect_total_pages"], label="total pages")
    assertion.assert_length(users, user_page["expect_count"], label="users in the page")
    if user_page["expect_first_id"] is not None:
        assertion.assert_equal(users[0]["id"], user_page["expect_first_id"], label="id of the first user")
