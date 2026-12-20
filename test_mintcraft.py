# test_mintcraft.py
"""
Tests for mintcraft module.
"""

import unittest
from mintcraft import mintcraft

class Testmintcraft(unittest.TestCase):
    """Test cases for mintcraft class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = mintcraft()
        self.assertIsInstance(instance, mintcraft)
        
    def test_run_method(self):
        """Test the run method."""
        instance = mintcraft()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
