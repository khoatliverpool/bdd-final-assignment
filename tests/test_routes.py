import unittest
from service import routes
import json
from tests.factories import product_dict




class TestRoutes(unittest.TestCase):
def setUp(self):
routes._reset_store()
self.app = routes.app.test_client()


def test_create_and_get_route(self):
data = product_dict(name="route-test")
resp = self.app.post('/products', data=json.dumps(data), content_type='application/json')
self.assertEqual(resp.status_code, 201)
j = resp.get_json()
pid = j['id']
get_resp = self.app.get(f'/products/{pid}')
self.assertEqual(get_resp.status_code, 200)
self.assertEqual(get_resp.get_json()['name'], 'route-test')


def test_list_route_and_query(self):
routes.create_product(product_dict(name='n1', category='catx', available=True))
routes.create_product(product_dict(name='n2', category='caty', available=False))
r = self.app.get('/products')
self.assertEqual(r.status_code, 200)
self.assertEqual(len(r.get_json()), 2)
r2 = self.app.get('/products?category=catx')
self.assertEqual(len(r2.get_json()), 1)


def test_update_and_delete(self):
p = routes.create_product(product_dict(name='tochange'))
pid = p['id']
up = self.app.put(f'/products/{pid}', data=json.dumps({'name': 'changed'}), content_type='application/json')
self.assertEqual(up.status_code, 200)
self.assertEqual(up.get_json()['name'], 'changed')
d = self.app.delete(f'/products/{pid}')
self.assertEqual(d.status_code, 200)




if __name__ == '__main__':
unittest.main()	