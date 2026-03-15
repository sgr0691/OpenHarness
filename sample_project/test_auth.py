import unittest
from auth import validate_password, hash_password

class TestAuth(unittest.TestCase):
    
    def test_validate_password_short(self):
        """Test that short passwords are rejected"""
        self.assertFalse(validate_password("abc"))  # Too short
        self.assertFalse(validate_password("12345"))  # Too short
    
    def test_validate_password_long(self):
        """Test that long enough passwords are accepted"""
        self.assertTrue(validate_password("abcdefgh"))  # 8 chars
        self.assertTrue(validate_password("12345678"))  # 8 chars
    
    def test_validate_password_exact_length(self):
        """Test password at exact length threshold"""
        # This will fail with current implementation
        self.assertTrue(validate_password("12345678"))  # Should pass but fails
    
    def test_hash_password(self):
        """Test that hashing works"""
        hashed = hash_password("test")
        self.assertIsInstance(hashed, int)

if __name__ == '__main__':
    unittest.main()
