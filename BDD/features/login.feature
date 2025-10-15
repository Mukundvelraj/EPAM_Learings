Feature: Login functionality
  As a registered user
  I want to log into the website
  So that I can access my account

  Scenario: Login successfully with valid credentials
    Given the user is on the SauceDemo login page
    When the user enters username "<username>" and password "<password>"
    And clicks the login button
    Then the webpage title should be "<title>"
    And the product label should be "<product label>"


    |username   | password |  title | product label
    |standard_user | secret_sauce | Swag Labs | Products
    |locked_out_user | secret_sauce | Swag Labs | Products
