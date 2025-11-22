import unittest
from rule_engine.engine import Rule

class TestRuleEngine(unittest.TestCase):
    def test_rule_match(self):
        rule = Rule("R1", "admin")
        packet = "GET /admin"
        self.assertTrue(rule.match(packet))

    def test_rule_no_match(self):
        rule = Rule("R2", "SELECT")
        packet = "GET /home"
        self.assertFalse(rule.match(packet))

if __name__ == "__main__":
    unittest.main()