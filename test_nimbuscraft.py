# test_nimbuscraft.py
"""
Tests for NimbusCraft module.
"""

import unittest
from nimbuscraft import NimbusCraft

class TestNimbusCraft(unittest.TestCase):
    """Test cases for NimbusCraft class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NimbusCraft()
        self.assertIsInstance(instance, NimbusCraft)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NimbusCraft()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
