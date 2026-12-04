Feature: Complete a product checkout

  Scenario: Order the configured product for the configured delivery country
    Given the demo login page is open
    When I sign in with the configured demo account
    Then the product catalog is displayed
    When I find the configured product in the catalog
    And I add the configured product to the cart
    Then the cart contains the configured product
    When I proceed to checkout
    And I search for the configured delivery country using its configured search text
    And I select the configured delivery country
    And I confirm the purchase
    Then the order success confirmation is displayed
