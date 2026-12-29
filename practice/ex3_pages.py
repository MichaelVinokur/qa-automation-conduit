class BasePage:


    def __init__(self, base_url: str) -> None:
        self.base_url = base_url


    def open(self, path: str) -> str:
        return self.base_url + path


class LoginPage(BasePage):
    path = "/login"

    def open_login(self) -> str:
        return self.open(self.path)


class SettingsPage(BasePage):
    def __init__(self, base_url: str, username: str) -> None:
        super().__init__(base_url)
        self.username = username


a = BasePage("http://localhost:4100")
print(a.open("/login"))

b = LoginPage("http://localhost:4100")
print(b.open_login())

c = SettingsPage("http://localhost:4100", "Michael")
print(c.username, c.base_url)

print( isinstance(b, BasePage))
print( isinstance(b, SettingsPage))