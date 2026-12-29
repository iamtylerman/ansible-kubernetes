import unittest

from network import validate


class Networks(unittest.TestCase):
    def setUp(self):
        self.site = dict(networks=["192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24"],
                         nodes=["192.0.2.10", "192.0.2.11"], live=False)

    def test_documentation_fixture(self):
        validate(self.site)

    def test_examples_never_live(self):
        with self.assertRaises(ValueError):
            validate(dict(self.site, live=True))

    def test_duplicate_or_invalid_node(self):
        for other in ("192.0.2.10", "192.0.2.255", "198.51.100.2"):
            with self.subTest(other=other), self.assertRaises(ValueError):
                validate(dict(self.site, nodes=["192.0.2.10", other]))

    def test_network_overlap_and_capacity(self):
        for subnet in ("192.0.2.0/24", "203.0.113.0/25", "198.51.100.0/26"):
            self.site["networks"][1] = subnet
            with self.subTest(subnet=subnet), self.assertRaises(ValueError):
                validate(self.site)
