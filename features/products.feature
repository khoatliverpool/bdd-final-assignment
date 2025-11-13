Feature: Product Management


Background:
Given the following products
| name | category | available | price |
| toy | kids | true | 10.5 |
| shirt | fashion | false | 19.99 |


Scenario: List all products
When I request the product list
Then I should see 2 products


Scenario: Search by name
When I search products by name "toy"
Then I should see products containing "toy"