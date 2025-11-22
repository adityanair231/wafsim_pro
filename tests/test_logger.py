import unittest
from forensic_logger.logger import ForensicLogger
import os

class TestLogger(unittest.TestCase):
    def test_log_encryption(self):
        logger = ForensicLogger(key=os.urandom(32))
        encrypted = logger.log("Test message")
        self.assertEqual(len(encrypted), 32)

if __name__ == "__main__":
    unittest.main()