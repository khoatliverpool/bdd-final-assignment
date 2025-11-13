import unittest
from service import routes
from tests.factories import product_dict




class TestModels(unittest.TestCase):
def setUp(self):
routes._reset_store()


def test_create_and_get(self):
data = product_dict(name="toy")
p = routes.create_product(data)
self.assertIsNotNone(p.get("id"))
got = routes.get_product(p["id"])
self.assertEqual(got["name"], "toy")


def test_update(self):
p = routes.create_product(product_dict(name="a"))
routes.update_product(p["id"], {"name": "b"})
self.assertEqual(routes.get_product(p["id"])["name"], "b")


def test_delete(self):
p = routes.create_product(product_dict())
self.assertTrue(routes.delete_product(p["id"]))
self.assertIsNone(routes.get_product(p["id"]))


def test_list_and_find(self):
routes.create_product(product_dict(name="alpha", category="c1", available=True))
routes.create_product(product_dict(name="beta", category="c2", available=False))
allp = routes.list_all()
self.assertEqual(len(allp), 2)
byname = routes.find_by_name("alpha")
self.assertEqual(len(byname), 1)
bycat = routes.find_by_category("c2")
self.assertEqual(len(bycat), 1)
byavail = routes.find_by_availability(True)
self.assertEqual(len(byavail), 1)




if __name__ == '__main__':
unittest.main()
unittest.main()