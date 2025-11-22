import unittest
from plugin_loader.loader import load_plugin

class TestPluginLoader(unittest.TestCase):
    def test_plugin_load(self):
        plugin = load_plugin("plugins/sql_injection.py")
        rules = plugin.get_rules()
        self.assertTrue(len(rules) > 0)

if __name__ == "__main__":
    unittest.main()