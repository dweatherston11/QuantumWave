# test_quantumwave.py
"""
Tests for QuantumWave module.
"""

import unittest
from quantumwave import QuantumWave

class TestQuantumWave(unittest.TestCase):
    """Test cases for QuantumWave class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = QuantumWave()
        self.assertIsInstance(instance, QuantumWave)
        
    def test_run_method(self):
        """Test the run method."""
        instance = QuantumWave()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
