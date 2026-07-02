
@inventory @smoke
Feature: SauceDemo Inventory
    As a logged-in SauceDemo user
    I want to browse and manage products
    So that I can purchase items

    Background:
        Given the user is logged in and on the inventory page

    Scenario: Products are displayed after login
        Then the inventory page should display products

    Scenario: Products can be sorted by name (A to Z)
        When the user sorts products by "Name (A to Z)"
        Then the products should be sorted alphabetically in ascending order

    Scenario: Products can be sorted by name (Z to A)
        When the user sorts products by "Name (Z to A)"
        Then the products should be sorted alphabetically in descending order

    Scenario: Products can be sorted by price (low to high)
        When the user sorts products by "Price (low to high)"
        Then the products should be sorted by price in ascending order

    Scenario: Products can be sorted by price (high to low)
        When the user sorts products by "Price (high to low)"
        Then the products should be sorted by price in descending order

    Scenario: A product can be added to the cart
        When the user adds "Sauce Labs Backpack" to the cart
        Then the cart badge should display "1"

    Scenario: A product can be removed from the cart
        Given "Sauce Labs Backpack" is in the cart
        When the user removes "Sauce Labs Backpack" from the cart
        Then the cart badge should not be displayed