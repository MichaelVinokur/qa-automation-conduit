from ex2_classes import User
def describe_status(code: int) -> str :
    a = {200:"OK",201:"Created",401:"Unauthorized",403:"Forbidden",404:"Not Found"}
    if code in a:
        return a[code] 
    else:
        raise ValueError(f"Unknown status code: {code}")


class LoginFailedError(Exception):
    pass

def login(user: User, password: str) -> None:
    if user.password != password:
        raise LoginFailedError()


try:
    print(describe_status(-300))

except ValueError as e:
    print(e)
finally:
    print("done")  

try:
    user = User("user1","email@gmail.com","12345678")
    login(user,"1234")

except LoginFailedError:
    print("password incorrect")

finally:
    print("done")           

        