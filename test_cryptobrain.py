# test_cryptobrain.py
"""
Tests for CryptoBrain module.
"""

import unittest
from cryptobrain import CryptoBrain

class TestCryptoBrain(unittest.TestCase):
    """Test cases for CryptoBrain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoBrain()
        self.assertIsInstance(instance, CryptoBrain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoBrain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
