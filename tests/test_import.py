import importlib
import unittest
class PackageSmokeTest(unittest.TestCase):
    def test_can_import_package(self):
        self.assertEqual(importlib.import_module("grantledger").__name__, "grantledger")
