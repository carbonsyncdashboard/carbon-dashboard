# API Reference

## BRSRAnalysisDashboard Class

Main class for carbon tracking analysis.

### Constructor

```python
BRSRAnalysisDashboard(data_file='data/sample_data.csv')
```

**Parameters:**
- `data_file` (str): Path to CSV data file

### Methods

#### load_data()
```python
dashboard.load_data()
```
Loads data from CSV file.

**Returns:** Boolean (True if successful)

#### calculate_metrics()
```python
dashboard.calculate_metrics()
```
Calculates emissions and derived metrics.

**Returns:** Boolean (True if successful)

#### create_visualizations()
```python
dashboard.create_visualizations()
```
Generates 7-panel dashboard visualization.

**Outputs:** `outputs/brsr_analysis_visualizations.png`

#### create_sector_comparison()
```python
dashboard.create_sector_comparison()
```
Creates sector-wise comparison charts.

**Outputs:** `outputs/sector_comparison.png`

#### generate_summary_stats()
```python
summary, sector_stats = dashboard.generate_summary_stats()
```
Calculates summary statistics.

**Returns:** Tuple of (summary dict, sector DataFrame)

#### generate_research_report()
```python
report = dashboard.generate_research_report()
```
Generates BRSR-compliant text report.

**Returns:** String (report text)

#### export_for_paper()
```python
dashboard.export_for_paper()
```
Exports data tables to Excel.

**Outputs:** Multiple .xlsx files in `outputs/`

## Attributes

- `data` (DataFrame): Loaded data
- `output_dir` (str): Output directory path
- `emission_factors` (dict): Emission factor database

---

Complete documentation: https://github.com/YOUR-USERNAME/carbonsync
