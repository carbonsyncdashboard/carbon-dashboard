# BRSR Compliance Guide

## What is BRSR?

**Business Responsibility and Sustainability Reporting (BRSR)** is a framework mandated by SEBI for top 1,000 listed companies in India.

## Principle 6: Environment

CarbonSync generates reports aligned with BRSR Principle 6 requirements.

### Required Disclosures

1. **Total GHG Emissions** (Scope 1, 2, 3) in tCO2e
2. **Emission Intensity** per revenue or production unit
3. **Methodology** and standards used
4. **Boundary** of reporting
5. **Assurance** status (if applicable)

## CarbonSync Output

```
================================================================================
BUSINESS RESPONSIBILITY AND SUSTAINABILITY REPORT
Principle 6: Environment
================================================================================

Total GHG Emissions (FY 2023-24): 15,234 tCO2e

Scope Breakdown:
- Scope 1 (Direct emissions): 8,456 tCO2e (55.5%)
- Scope 2 (Purchased electricity): 4,123 tCO2e (27.1%)
- Scope 3 (Value chain): 2,655 tCO2e (17.4%)

Emission Intensity: 12.5 tCO2e per ₹ Crore revenue

Methodology: IPCC 2006 Guidelines, GHG Protocol Corporate Standard
Calculation tool: CarbonSync v1.0 (Open-source)
```

## Completing Your BRSR

### Step 1: Generate Report
```python
dashboard = BRSRAnalysisDashboard('fy_2023_24.csv')
dashboard.load_data()
dashboard.calculate_metrics()
report = dashboard.generate_research_report()
```

### Step 2: Review Output
Check `outputs/research_findings_report.txt`

### Step 3: Add Company Details
Manually add:
- Company name
- Reporting boundary
- Assurance details
- Comparative data (previous years)

### Step 4: Submit
Include in your annual report's BRSR section

## Best Practices

✅ **DO:**
- Use full financial year data
- Include all operations
- Document methodology
- Get third-party assurance

❌ **DON'T:**
- Cherry-pick favorable data
- Change methodology year-to-year
- Exclude significant sources

---

For questions: support@carbonsync.org
