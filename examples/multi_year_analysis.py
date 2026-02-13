"""
CarbonSync - Multi-Year Analysis Example

Shows how to analyze and compare multiple years of data.
"""

from carbonsync import BRSRAnalysisDashboard
import pandas as pd

def analyze_year(year, filename):
    """Analyze a single year of data"""
    print(f"\nAnalyzing FY {year}...")
    print("-"*60)
    
    dashboard = BRSRAnalysisDashboard(filename)
    dashboard.load_data()
    dashboard.calculate_metrics()
    
    summary, _ = dashboard.generate_summary_stats()
    
    return {
        'year': year,
        'total_emissions': summary['total_emissions'],
        'avg_emissions': summary['avg_emissions'],
        'companies': summary['total_companies']
    }

def main():
    print("="*60)
    print("Multi-Year Carbon Tracking Analysis")
    print("="*60)
    
    # Define years and files
    years_data = [
        ('2021-22', 'data/fy_2021_22.csv'),
        ('2022-23', 'data/fy_2022_23.csv'),
        ('2023-24', 'data/fy_2023_24.csv'),
    ]
    
    # Analyze each year
    results = []
    for year, filename in years_data:
        try:
            result = analyze_year(year, filename)
            results.append(result)
        except FileNotFoundError:
            print(f"⚠️  File not found: {filename}")
            print("   Using demo data instead...")
            result = analyze_year(year, 'data/sample_data.csv')
            results.append(result)
    
    # Create comparison DataFrame
    df_comparison = pd.DataFrame(results)
    
    # Calculate year-over-year changes
    print("\n" + "="*60)
    print("YEAR-OVER-YEAR COMPARISON")
    print("="*60)
    print(df_comparison.to_string(index=False))
    
    # Calculate trends
    print("\n" + "="*60)
    print("TRENDS")
    print("="*60)
    
    if len(results) >= 2:
        first_year = results[0]['total_emissions']
        last_year = results[-1]['total_emissions']
        change = ((last_year - first_year) / first_year) * 100
        
        print(f"Total change: {change:+.1f}%")
        
        if change > 0:
            print("⚠️  Emissions increased - review reduction strategies")
        elif change < 0:
            print("✓ Emissions decreased - good progress!")
        else:
            print("Emissions stable")
    
    print("\n" + "="*60)
    print("Multi-year analysis complete!")
    print("="*60)

if __name__ == "__main__":
    main()
