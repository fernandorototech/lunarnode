# test_lunarnode.py
"""
Tests for lunarnode module.
"""

import unittest
from lunarnode import lunarnode

class Testlunarnode(unittest.TestCase):
    """Test cases for lunarnode class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = lunarnode()
        self.assertIsInstance(instance, lunarnode)
        
    def test_run_method(self):
        """Test the run method."""
        instance = lunarnode()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
