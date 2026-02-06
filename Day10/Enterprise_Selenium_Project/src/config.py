BASE_URL = "https://the-internet.herokuapp.com/login"

VALID_USER = {
    "username": "tomsmith",
    "password": "SuperSecretPassword!"
}

INVALID_USER = [
    {"username": "wrong_user", "password": "SuperSecretPassword!"},
    {"username": "tomsmith", "password": "WrongPassword!"},
    {"username": "", "password": ""},
]

EXPECTED_MESSAGES = {
    "success": "You logged into a secure area!",
    "invalid_username": "Your username is invalid!",
    "invalid_password": "Your password is invalid!"
}