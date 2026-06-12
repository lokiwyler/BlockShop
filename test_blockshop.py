# test_blockshop.py
"""
Tests for BlockShop module.
"""

import unittest
from blockshop import BlockShop

class TestBlockShop(unittest.TestCase):
    """Test cases for BlockShop class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockShop()
        self.assertIsInstance(instance, BlockShop)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockShop()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
