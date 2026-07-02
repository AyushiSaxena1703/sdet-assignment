@checkout @smoke
Feature: SauceDemo Checkout
    As a customer
    I want to complete the checkout process
    So that I can successfully place my order

    Background:
        Given the user has a product in the cart
        And the user is on the checkout information page

    Scenario Outline: Checkout validation for required fields
        When the user enters "<first_name>", "<last_name>", and "<postal_code>"
        Then the checkout error message should contain "<error_message>"

        Examples:
            | first_name | last_name | postal_code | error_message              |
            |            | Doe       | 12345       | First Name is required     |
            | John       |           | 12345       | Last Name is required      |
            | John       | Doe       |             | Postal Code is required    |

    Scenario: Verify order summary
        When the user enters "John", "Doe", and "12345"
        Then the checkout overview page should be displayed
        And the order summary should be displayed

    Scenario: Complete checkout successfully
        When the user enters "John", "Doe", and "12345"
        And the user finishes the checkout
        Then the checkout complete page should be displayed
        And the success message should be displayed
