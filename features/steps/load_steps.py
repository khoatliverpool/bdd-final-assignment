from behave import given
from service import routes




@given('the following products')
def step_impl(context):
# context.table is a behave table: each row is a dict-like object
for row in context.table:
routes.create_product({
'name': row['name'],
'category': row['category'],
'available': row.get('available', 'False').lower() in ('true', '1', 'yes'),
'price': float(row.get('price', 0) or 0),
})