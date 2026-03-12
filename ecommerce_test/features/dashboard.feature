Feature: Dashboard Product Sorting
  As a user
  I want to see products sorted correctly on the dashboard
  So that I can view products from low to high price or high to low price

  Scenario: Verify products sort from Low to High
    Given User logged in
    When User sort products by "Low to High (Price)"
    Then products should be displayed from lowest price to highest price

  Scenario: Verify products sort from High to Low
    Given User logged in
    When User sort products by "High to Low (Price)"
    Then products should be displayed from highest price to lowest price