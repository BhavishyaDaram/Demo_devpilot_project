import unittest

from shop.validators import validate_email


class ValidateEmailTests(unittest.TestCase):
    def test_valid_address(self):
        self.assertTrue(validate_email("user@example.com"))

    def test_missing_at_sign(self):
        self.assertFalse(validate_email("plainaddress"))


if __name__ == "__main__":
    unittest.main()
