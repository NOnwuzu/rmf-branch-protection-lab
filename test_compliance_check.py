import unittest
from compliance_check import validate_control_status


class ComplianceTests(unittest.TestCase):

    def test_valid_status(self):
        self.assertTrue(
            validate_control_status("Implemented")
        )

    def test_invalid_status(self):
        self.assertFalse(
            validate_control_status("Unknown")
        )


if __name__ == "__main__":
    unittest.main()
