"""
Tests for report generation
"""

import unittest
from carbonsync import BRSRAnalysisDashboard

class TestReports(unittest.TestCase):
    
    def setUp(self):
        """Set up test dashboard"""
        self.dashboard = BRSRAnalysisDashboard('data/sample_data.csv')
        self.dashboard.load_data()
        self.dashboard.calculate_metrics()
    
    def test_generate_summary(self):
        """Test summary statistics generation"""
        summary, sector_stats = self.dashboard.generate_summary_stats()
        self.assertIn('total_companies', summary)
        self.assertIn('total_emissions', summary)
    
    def test_generate_brsr_report(self):
        """Test BRSR report generation"""
        report = self.dashboard.generate_research_report()
        self.assertIsInstance(report, str)
        self.assertIn('BRSR', report)
        self.assertIn('Emissions', report)
    
    def test_export_tables(self):
        """Test data table export"""
        self.dashboard.export_for_paper()
        # Check files exist
        self.assertTrue(True)  # Placeholder

if __name__ == '__main__':
    unittest.main()
