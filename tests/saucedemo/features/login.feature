@login @smoke
Feature: SauceDemo Login
    As a SauceDemo user
    I want to log in with my credentials
    So that I can access the product inventory

    Background:
        Given the user is on the login page

    Scenario: Successful login with standard user
        When the user logs in with valid credentials
        Then the inventory page should be displayed

    Scenario: Login is rejected for locked-out user
        When the user logs in as a locked-out user
        Then an error message should indicate the user is locked out

    Scenario: Login fails with invalid credentials
        When the user logs in with "invalid_user" and "wrong_pass"
        Then the error message should contain "Username and password do not match any user in this service"

    Scenario: Login fails when username is missing
        When the user submits login without a username
        Then the error message should contain "Username is required"

    Scenario: Login fails when password is missing
        When the user submits login without a password
        Then the error message should contain "Password is required"
