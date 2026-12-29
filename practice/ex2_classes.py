class User:
    def __init__(self, username: str,email: str, password: str) ->  None:
        self.username = username
        self.email = email
        self.password = password


    def is_valid_email(self) -> bool:
        return (self.email).count("@") == 1 and "." in self.email[(self.email).find("@"):] 


    def is_strong_password(self) -> bool:
         return len(self.password) >= 8 and any(char.isdigit() for char in self.password)


    def __repr__(self) -> str:
        return f"User(username='{self.username}')"


if __name__ == "__main__":
    a = User("user1","email@gmail.com","12345678")
    print(a.is_valid_email())
    print(a.is_strong_password())
    print(a)

    b = User("user2","email@gmail.com","abcdefgh")
    print(b.is_valid_email())
    print(b.is_strong_password())
    print(b)

    c = User("user3","emailgmail.com","12345678")
    print(c.is_valid_email())
    print(c.is_strong_password())
    print(c)