"""
Tests for visualization generation
"""

import unittest
import os
from carbonsync import BRSRAnalysisDashboard

class TestVisualizations(unittest.TestCase):
    
    def setUp(self):
        """Set up test dashboard"""
        self.dashboard = BRSRAnalysisDashboard('data/sample_data.csv')
        self.dashboard.load_data()
        self.dashboard.calculate_metrics()
    
    def test_create_visualizations(self):
        """Test main visualization creation"""
        self.dashboard.create_visualizations()
        output_path = os.path.join(self.dashboard.output_dir, 'brsr_analysis_visualizations.png')
        self.assertTrue(os.path.exists(output_path))
    
    def test_sector_comparison(self):
        """Test sector comparison charts"""
        self.dashboard.create_sector_comparison()
        output_path = os.path.join(self.dashboard.output_dir, 'sector_comparison.png')
        self.assertTrue(os.path.exists(output_path))

if __name__ == '__main__':
    unittest.main()
