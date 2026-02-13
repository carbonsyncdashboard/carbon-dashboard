"""
CarbonSync - Basic Usage Example

This example shows how to load data, calculate emissions, and generate reports.
"""

from carbonsync import BRSRAnalysisDashboard

def main():
    print("="*60)
    print("CarbonSync - Basic Usage Example")
    print("="*60)
    
    # Step 1: Initialize dashboard
    print("\nStep 1: Initializing dashboard...")
    dashboard = BRSRAnalysisDashboard('data/sample_data.csv')
    
    # Step 2: Load data
    print("Step 2: Loading data...")
    success = dashboard.load_data()
    if not success:
        print("Error loading data!")
        return
    
    # Step 3: Calculate emissions
    print("Step 3: Calculating emissions...")
    dashboard.calculate_metrics()
    
    # Step 4: Generate summary
    print("Step 4: Generating summary statistics...")
    summary, sector_stats = dashboard.generate_summary_stats()
    
    print(f"\nTotal companies analyzed: {summary['total_companies']}")
    print(f"Total emissions: {summary['total_emissions']:,.0f} tCO2e")
    print(f"Average emissions: {summary['avg_emissions']:,.0f} tCO2e")
    
    # Step 5: Create visualizations
    print("\nStep 5: Creating visualizations...")
    dashboard.create_visualizations()
    dashboard.create_sector_comparison()
    print("✓ Visualizations saved to outputs/")
    
    # Step 6: Generate BRSR report
    print("\nStep 6: Generating BRSR report...")
    report = dashboard.generate_research_report()
    print("✓ Report saved to outputs/research_findings_report.txt")
    
    # Step 7: Export data tables
    print("\nStep 7: Exporting data tables...")
    dashboard.export_for_paper()
    print("✓ Tables saved to outputs/")
    
    print("\n" + "="*60)
    print("Analysis complete! Check the outputs/ folder.")
    print("="*60)

if __name__ == "__main__":
    main()
