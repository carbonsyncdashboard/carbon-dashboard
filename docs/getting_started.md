# Getting Started with CarbonSync

Welcome to CarbonSync! This guide will help you set up and run your first carbon tracking analysis.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Basic familiarity with CSV files
- Internet connection (for Google Colab)

## Installation Options

### Option 1: Google Colab (Recommended for Beginners)

**No installation required!**

1. Click the "Open in Colab" badge in the README
2. Run all cells (Runtime → Run all)
3. Upload your data or use demo data
4. Download results

**Advantages:**
- Zero setup
- Works on any device
- No software installation
- Cloud computing power

### Option 2: Local Installation

**For users who want to run CarbonSync on their computer:**

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/carbonsync.git
cd carbonsync

# 2. Create virtual environment (recommended)
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify installation
python carbonsync.py --version
```

## Quick Start Guide

### Step 1: Try with Demo Data

```bash
python carbonsync.py --demo
```

This runs CarbonSync with sample data and generates:
- Emission calculations
- Visualizations
- BRSR report
- Summary statistics

**Expected output location:** `outputs/` folder

### Step 2: Prepare Your Data

Create a CSV file with these columns:

| Column | Description | Example |
|--------|-------------|---------|
| Date | Transaction date | 2024-01-15 |
| Cost Center | Department/unit | Manufacturing |
| Activity Type | Specific activity | Electricity |
| Quantity | Amount consumed | 1500 |
| Unit | Measurement unit | kWh |
| Cost | Expenditure (₹) | 12000 |

**Sample row:**
```csv
2024-01-15,Manufacturing,Electricity,1500,kWh,12000
```

See `data/sample_data.csv` for complete example.

### Step 3: Run Analysis on Your Data

```python
from carbonsync import BRSRAnalysisDashboard

# Initialize dashboard
dashboard = BRSRAnalysisDashboard('your_data.csv')

# Load data
dashboard.load_data()

# Calculate emissions
dashboard.calculate_metrics()

# Generate visualizations
dashboard.create_visualizations()
dashboard.create_sector_comparison()

# Export BRSR report
dashboard.generate_research_report()

# Export data tables
dashboard.export_for_paper()
```

### Step 4: Review Results

Check the `outputs/` folder for:

1. **brsr_analysis_visualizations.png** - Main dashboard with 7 charts
2. **sector_comparison.png** - Sector analysis
3. **research_findings_report.txt** - Complete BRSR report
4. **summary_statistics.txt** - Key metrics
5. **table1_descriptive_stats.xlsx** - Statistical summary
6. **table2_sector_summary.xlsx** - Sector breakdown
7. **table3_complete_dataset.xlsx** - Full data with emissions

## Understanding Your Results

### Emission Scopes

**Scope 1 (Direct Emissions):**
- Company-owned vehicles
- On-site fuel combustion
- Generators, boilers

**Scope 2 (Indirect - Energy):**
- Purchased electricity
- Purchased heating/cooling

**Scope 3 (Indirect - Value Chain):**
- Employee commuting
- Business travel
- Waste disposal
- Purchased goods

### Key Metrics

**Total Emissions (tCO2e):**
Sum of all Scope 1, 2, and 3 emissions

**Emission Intensity:**
Emissions per unit of revenue (tCO2e per ₹ Crore)

**Cost per tCO2e:**
How much you spend to emit one tonne of CO2

**Emissions per Employee:**
Total emissions divided by workforce

## Common Use Cases

### Use Case 1: Monthly Tracking

```python
# Load current month's data
dashboard = BRSRAnalysisDashboard('january_2024.csv')
dashboard.load_data()
dashboard.calculate_metrics()

# Compare with previous month
# (manually compare statistics)
```

### Use Case 2: Annual BRSR Report

```python
# Load full year data
dashboard = BRSRAnalysisDashboard('fy_2023_24.csv')
dashboard.load_data()
dashboard.calculate_metrics()

# Generate BRSR-compliant report
report = dashboard.generate_research_report()

# Report saved to outputs/research_findings_report.txt
```

### Use Case 3: Hotspot Identification

```python
# Run analysis
dashboard.create_visualizations()

# Review "Total Emissions by Cost Center" chart
# Identify highest emitting departments
```

## Customization

### Adding Custom Emission Factors

```python
# Add your own emission factor
dashboard.emission_factors['custom_activity'] = {
    'factor': 2.5,  # tCO2e per unit
    'unit': 'kg',
    'scope': 1,
    'source': 'Company measurement'
}
```

### Changing Output Directory

```python
dashboard.output_dir = 'my_custom_folder'
```

## Troubleshooting

### Problem: "File not found" error

**Solution:** Check file path is correct
```python
import os
print(os.path.exists('your_data.csv'))  # Should print True
```

### Problem: "Invalid data" error

**Solution:** Verify CSV format
- Check column names match exactly
- Ensure dates are YYYY-MM-DD format
- Verify numbers don't have commas

### Problem: Visualizations not showing

**Solution:** Install matplotlib
```bash
pip install matplotlib seaborn
```

### Problem: Emission factors missing

**Solution:** Activity type doesn't match database
- Check spelling of Activity Type
- Use standard names (Electricity, Diesel, etc.)
- Or add custom factor (see Customization above)

## Next Steps

1. **Read Data Preparation Guide** - Learn CSV best practices
2. **Review Emission Factors Guide** - Understand calculation methodology
3. **Check BRSR Compliance Guide** - Ensure regulatory readiness
4. **Explore Examples** - See advanced usage in `examples/` folder

## Getting Help

- **Documentation:** Browse `docs/` folder
- **Examples:** Check `examples/` folder
- **Issues:** Report bugs on GitHub Issues
- **Discussions:** Ask questions on GitHub Discussions
- **Email:** support@carbonsync.org

## Video Tutorial

*Coming soon: 5-minute walkthrough video*

## FAQ

**Q: How often should I run CarbonSync?**
A: Monthly for tracking, annually for BRSR reporting.

**Q: Can I use this for multiple companies?**
A: Yes! Just prepare separate CSV files for each.

**Q: Is my data kept private?**
A: Yes, CarbonSync runs locally or in your Colab session. No data is transmitted.

**Q: Can I modify the code?**
A: Absolutely! It's open-source (MIT license).

**Q: How accurate are the calculations?**
A: Uses standard IPCC/GHG Protocol factors. Accuracy depends on input data quality.

---

**Ready to track your carbon emissions?** Load your data and run CarbonSync! 🌿
