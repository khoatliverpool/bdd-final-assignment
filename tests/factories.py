from faker import Faker
fake = Faker()




def product_dict(name=None, category=None, available=None, price=None):
return {
"name": name or fake.word(),
"category": category or fake.word(),
"available": available if available is not None else fake.boolean(),
"price": price if price is not None else round(fake.random_number(digits=2), 2),
}