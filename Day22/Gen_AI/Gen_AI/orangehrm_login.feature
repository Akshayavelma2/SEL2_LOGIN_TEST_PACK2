Feature: OrangeHRM Login

  Scenario: Successful login with valid credentials
    Given the user is on the OrangeHRM login page
    When they enter valid OrangeHRM credentials
    Then they should see the OrangeHRM dashboard

  Scenario: Unsuccessful login with invalid credentials
    Given the user is on the OrangeHRM login page
    When they enter invalid OrangeHRM credentials
    Then they should see an error message

  Scenario: Login with empty credentials
    Given the user is on the OrangeHRM login page
    When they click the login button without entering credentials
    Then they should see required field validation messages