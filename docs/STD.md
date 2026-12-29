# STD - Conduit

## Sign up

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| SU-01 | Sign up with a taken email | User with email "michael1@test.com" exists, no user with username "michael9" exists | 1. Open /register 2. Enter username "michael9", email "michael1@test.com", password "Test1234!" 3. Click "Sign up" | Error that the email is taken, no user created | 409, "email has already been taken" | Pass |
| SU-02 | Sign up with a taken username | User with username "michael1" exists | 1. Open /register 2. Enter username "michael1", email "michael2@test.com", password "Test1234!" 3. Click "Sign up" | Error that the username is taken, no user created | 409, "username has already been taken" | Pass |
| SU-03 | Sign up with an invalid email | None | 1. Open /register 2. Enter username "michael3", email "abc", password "Test1234!" 3. Click "Sign up" | Error that the email is invalid, no user created | 422, "email value is not a valid email address: The email address is not valid. It must have exactly one @-sign." | Pass |
| SU-04 | Sign up with valid data | No user with username "michael1" or email "michael1@test.com" exists | 1. Open /register 2. Enter username "michael1", email "michael1@test.com", password "Test1234!" 3. Click "Sign up" | User is created, logged in automatically and sent to the home page | 201, logged in, home page with Global Feed is shown | Pass |
| SU-05 | Sign up with no password | No user with username "michael4" or email "michael4@test.com" exists | 1. Open /register 2. Enter username "michael4", email "michael4@test.com", password "" 3. Click "Sign up" | Error that the password is missing, no user created | 422, "password can't be blank" | Pass |
| SU-06 | Sign up with short password | No user with username "michael9" or email "michael9@test.com" exists | 1. Open /register 2. Enter username "michael9", email "michael9@test.com", password "1" 3. Click "Sign up" |  Error that the password is too short, no user created | 201, logged in, home page with Global Feed is shown | Fail |
| SU-07 | Sign up with non english username and with spaces | No user with username "מ י כ א ל 10" or email "michael10@test.com" exists | 1. Open /register 2. Enter username "מ י כ א ל 10", email "michael10@test.com", password "Test1234!" 3. Click "Sign up" | User is created | 201, logged in, home page with Global Feed is shown | Pass |


## Sign in

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| SI-01 | Sign in with a valid email and password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "Test1234!" 3. Click "Sign in" | User is logged in and sent to the home page | 200, logged in, home page with Global Feed is shown | Pass |
| SI-02 | Sign in with a valid email and invalid password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "123" 3. Click "Sign in" | Generic error that the credentials are invalid, user is not logged in | 401, not logged in, "credentials invalid" | Pass |
| SI-03 | Sign in with an invalid email and valid password | No user with email "michael100@test.com" exists | 1. Open /login 2. Enter email "michael100@test.com", password "Test1234!" 3. Click "Sign in" | Generic error that the credentials are invalid, user is not logged in | 401, not logged in, "credentials invalid" | Pass |
| SI-04 | Sign in with an empty password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "" 3. Click "Sign in" | Error that the password is missing, user is not logged in | 422, "password can't be blank" | Pass |