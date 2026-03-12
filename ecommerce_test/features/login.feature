Feature: Login
  Scenario: Negative login
    Given User open the login page
    When User login with "mymail@qabrains.com" and "Password12"
    Then User should see login error messages