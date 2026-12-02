"""POST /api/users. One test, one table: tests/json_files/users/new_users.json. The rows are inputs only: what must
come back is what was sent."""

import pytest

pytestmark = pytest.mark.api


def test_a_new_user_is_answered_with_what_was_sent(new_user, api, assertion):
    response = api.users_client.create_user(new_user["name"], new_user["job"]).expect(201)

    body = response.body
    assertion.assert_equal(body["name"], new_user["name"], label="name")
    assertion.assert_equal(body["job"], new_user["job"], label="job")
    assertion.assert_not_empty(body["id"], label="id the service made up")
    assertion.assert_not_empty(body["createdAt"], label="time the service made up")
