@cart @smoke
Feature: SauceDemo Cart
    As a logged-in SauceDemo user
    I want to manage my shopping cart
    So that I can review items before checkout

    Background:
        Given the user is logged in and on the inventory page

    Scenario: Added products appear in the cart with correct name and price
        When the user adds "Sauce Labs Backpack" to the cart
        And the user opens the shopping cart
        Then the cart should contain "Sauce Labs Backpack"
        And the cart should display the correct price for "Sauce Labs Backpack"

    Scenario: A product can be removed from the cart
        Given "Sauce Labs Backpack" is in the cart
        When the user opens the shopping cart
        And the user removes "Sauce Labs Backpack" from the cart
        Then the cart should be empty

    Scenario: User can continue shopping from the cart page
        Given "Sauce Labs Backpack" is in the cart
        When the user opens the shopping cart
        And the user continues shopping
        Then the inventory page should be displayed

    Scenario: User can proceed to checkout from the cart page
        Given "Sauce Labs Backpack" is in the cart
        When the user opens the shopping cart
        And the user proceeds to checkout
        Then the checkout information page should be displayed