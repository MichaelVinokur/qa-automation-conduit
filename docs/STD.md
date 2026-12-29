# STD - Conduit

## Sign up

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| SU-01 | Sign up with a taken email | User with email "michael1@test.com" exists, no user with username "michael9" exists | 1. Open /register 2. Enter username "michael9", email "michael1@test.com", password "Test1234!" 3. Click "Sign up" | Error that the email is taken, no user created | POST, 409, "email has already been taken" | Pass |
| SU-02 | Sign up with a taken username | User with username "michael1" exists | 1. Open /register 2. Enter username "michael1", email "michael2@test.com", password "Test1234!" 3. Click "Sign up" | Error that the username is taken, no user created | POST, 409, "username has already been taken" | Pass |
| SU-03 | Sign up with an invalid email | None | 1. Open /register 2. Enter username "michael3", email "abc", password "Test1234!" 3. Click "Sign up" | Error that the email is invalid, no user created | POST, 422, "email value is not a valid email address: The email address is not valid. It must have exactly one @-sign." | Pass |
| SU-04 | Sign up with valid data | No user with username "michael1" or email "michael1@test.com" exists | 1. Open /register 2. Enter username "michael1", email "michael1@test.com", password "Test1234!" 3. Click "Sign up" | User is created, logged in automatically and sent to the home page | POST, 201, logged in, home page with Global Feed is shown | Pass |
| SU-05 | Sign up with no password | No user with username "michael4" or email "michael4@test.com" exists | 1. Open /register 2. Enter username "michael4", email "michael4@test.com", password "" 3. Click "Sign up" | Error that the password is missing, no user created | POST, 422, "password can't be blank" | Pass |
| SU-06 | Sign up with short password | No user with username "michael9" or email "michael9@test.com" exists | 1. Open /register 2. Enter username "michael9", email "michael9@test.com", password "1" 3. Click "Sign up" | Error that the password is too short, no user created | POST, 201, logged in, home page with Global Feed is shown | Fail |
| SU-07 | Sign up with non english username and with spaces | No user with username "מ י כ א ל 10" or email "michael10@test.com" exists | 1. Open /register 2. Enter username "מ י כ א ל 10", email "michael10@test.com", password "Test1234!" 3. Click "Sign up" | User is created | POST, 201, logged in, home page with Global Feed is shown | Pass |

## Sign in

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| SI-01 | Sign in with a valid email and password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "Test1234!" 3. Click "Sign in" | User is logged in and sent to the home page | POST, 200, logged in, home page with Global Feed is shown | Pass |
| SI-02 | Sign in with a valid email and invalid password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "123" 3. Click "Sign in" | Generic error that the credentials are invalid, user is not logged in | POST, 401, not logged in, "credentials invalid" | Pass |
| SI-03 | Sign in with an invalid email and valid password | No user with email "michael100@test.com" exists | 1. Open /login 2. Enter email "michael100@test.com", password "Test1234!" 3. Click "Sign in" | Generic error that the credentials are invalid, user is not logged in | POST, 401, not logged in, "credentials invalid" | Pass |
| SI-04 | Sign in with an empty password | User with email "michael1@test.com" and password "Test1234!" exists | 1. Open /login 2. Enter email "michael1@test.com", password "" 3. Click "Sign in" | Error that the password is missing, user is not logged in | POST, 422, "password can't be blank" | Pass |

## Articles

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| AR-01 | Publish an article with valid data | User "michael1" is logged in | 1. Open /editor 2. Enter title "My first article", description "about me", body "hello" 3. Click "Publish Article" | Article is published and its page is shown | POST, 201, article page is shown | Pass |
| AR-02 | Change the title of an article | User "michael1" is logged in and has an article "My first article" | 1. Open / and click the article 2. Click "Edit Article" 3. Change the title to "My updated article" 4. Click "Publish Article" | Article page shows the new title | PUT, 200, new title is shown | Pass |
| AR-03 | Publish an article with no title | User "michael1" is logged in | 1. Open /editor 2. Leave the title empty, enter description "about me", body "hello" 3. Click "Publish Article" | Error that the title is missing, article is not published | POST, 422, "titlecan't be blank" | Pass |
| AR-04 | Delete an article | User "michael1" is logged in and has an article "My first article" | 1. Open / and click the article 2. Click "Delete Article" | Article is deleted and no longer shown in Global Feed | DELETE, 204, article is not in Global Feed | Pass |
| AR-05 | Publish an article with no body | User "michael1" is logged in | 1. Open /editor 2. Enter title "My first article", description "about me", leave the body empty 3. Click "Publish Article" | Error that the body is missing, article is not published | POST, 422, "bodycan't be blank" | Pass |
| AR-06 | View an article of another user | User "michael3" is logged in, user "michael1" has an article "test" | 1. Open /article/test | Article is shown without "Edit Article" and "Delete Article" buttons | Article is shown, like, follow and comment are available, no edit or delete buttons | Pass |
| AR-07 | Edit an article of another user by URL | User "michael3" is logged in, user "michael1" has an article "test" | 1. Open /editor/test 2. Change the title to "test is gone" 3. Click "Publish Article" | Error that editing is not allowed, article is not changed | PUT, 403, "articleforbidden", article is not changed | Pass |

## Comments

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| CO-01 | Add a comment to an article | User "michael3" is logged in, user "michael1" has an article "test" | 1. Open /article/test 2. Write the comment "test" 3. Click "Post comment" | Comment is added and shown under the article | POST, 201, comment is shown | Pass |
| CO-02 | Add an empty comment | User "michael3" is logged in, user "michael1" has an article "test" | 1. Open /article/test 2. Leave the comment box empty 3. Click "Post Comment" | Error that the comment is empty, comment is not added | POST, 422, "bodyInput should be a valid string", comment is not added | Pass |
| CO-03 | Delete your own comment | User "michael3" is logged in and has a comment on the article "test" of user "michael1" | 1. Open /article/test 2. Click the trash icon on the comment | Comment is deleted and no longer shown | DELETE, 204, comment is not shown | Pass |
| CO-04 | Add a comment with only spaces | User "michael3" is logged in, user "michael1" has an article "test" | 1. Open /article/test 2. Write a comment of 5 spaces 3. Click "Post Comment" | Error that the comment is empty, comment is not added | POST, 201, an empty comment is shown | Fail |

## Follow

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| FO-01 | Articles of a followed user are shown in Your Feed | User "michael3" is logged in and does not follow "michael1", user "michael1" has an article "test" | 1. Open /article/test 2. Click "Follow michael1" 3. Open / and click "Your Feed" | Article "test" is shown in Your Feed | article is shown | Pass |

## Favorites

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| FA-01 | Favorite an article | User "michael3" is logged in and has not favorited the article "test" of user "michael1" | 1. Open /article/test 2. Click "Favorite Article" | The favorite counter goes up by 1 | POST, 200, counter went up by 1 | Pass |

## Settings

| ID | Title | Precondition | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| ST-01 | Change the username | User "michael1" is logged in, no user with username "michael-test" exists | 1. Open /settings 2. Change the username to "michael-test" 3. Click "Update Settings" | The new username is saved and shown in the header | PUT, 200, new username is shown | Pass |
