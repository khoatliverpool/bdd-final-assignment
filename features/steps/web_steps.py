from behave import when, then
from service import routes




@when('I request the product list')
def step_impl(context):
# use Flask test client to call the app
context.client = routes.app.test_client()
resp = context.client.get('/products')
context.response = resp




@then('I should see {count:d} products')
def step_impl(context, count):
assert context.response.status_code == 200
data = context.response.get_json()
assert len(data) == count




@when('I search products by name "{name}"')
def step_impl(context, name):
context.client = routes.app.test_client()
context.response = context.client.get(f'/products?name={name}')




@then('I should see products containing "{text}"')
def step_impl(context, text):
assert context.response.status_code == 200
data = context.response.get_json()
assert any(text in p['name'] for p in data)