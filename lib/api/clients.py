from lib.api.base import HttpClient
from lib.api.endpoints import AuthEndpoint, UsersEndpoint
from lib.constants import environment_data


# one client per service or area, every method is one or two lines
class UsersClient(HttpClient):
    def __init__(self):
        super().__init__(environment_data["base_url"])

    def list_users(self, page):
        return self.get(UsersEndpoint.list_users, params={"page": page})

    def get_user(self, user_id):
        return self.get(UsersEndpoint.get_user.format(user_id=user_id))

    def create_user(self, name, job):
        return self.post(UsersEndpoint.create_user, json={"name": name, "job": job})


# same base url as UsersClient here, a different service would use its own url
class AuthClient(HttpClient):
    def __init__(self):
        super().__init__(environment_data["base_url"])

    def login(self, credentials):
        return self.post(AuthEndpoint.login, json=credentials)

    def register(self, credentials):
        return self.post(AuthEndpoint.register, json=credentials)
