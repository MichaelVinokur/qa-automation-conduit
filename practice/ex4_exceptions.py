from ex2_classes import User
def describe_status(code):
    a = {200:"OK",201:"Created",401:"Unauthorized",403:"Forbidden",404:"Not Found"}
    if code in a:
        return a.get(code) 
    else:
        raise ValueError(f"Unknown status code: {code}")


class LoginFailedError(Exception):
    pass

def login(user, password):
    if user.password != password:
        raise LoginFailedError()


try:
    print(describe_status(-300))

except ValueError as a:
    print(a)
finally:
    print("done")  

try:
    a = User("user1","email@gmail.com","12345678")
    login(a,"1234")

except LoginFailedError:
    print("password incorrect")

finally:
    print("done")           

        