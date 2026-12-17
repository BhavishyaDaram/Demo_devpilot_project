import unittest

from shop.validators import validate_email


class ValidateEmailTests(unittest.TestCase):
    def test_valid_address(self):
        self.assertTrue(validate_email("user@example.com"))

    def test_missing_at_sign(self):
        self.assertFalse(validate_email("plainaddress"))

    def test_missing_local_part(self):
        self.assertFalse(validate_email("@example.com"))

    def test_missing_domain_part(self):
        self.assertFalse(validate_email("user@"))

    def test_domain_without_dot(self):
        self.assertFalse(validate_email("user@example"))

    def test_multiple_at_signs(self):
        self.assertFalse(validate_email("user@@example.com"))


if __name__ == "__main__":
    unittest.main()
