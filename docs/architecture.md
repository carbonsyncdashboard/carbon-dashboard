# System Architecture

## Overview

CarbonSync follows a modular, four-layer architecture:

```
┌─────────────────────────────────────┐
│         INPUT LAYER                 │
│  CSV Data Upload / File Selection   │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│      PROCESSING LAYER               │
│  - Emission Factor Mapping          │
│  - Data Validation                  │
│  - Activity Classification          │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│       ANALYSIS LAYER                │
│  - Emission Calculations            │
│  - Statistical Analysis             │
│  - Scope Classification             │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│        OUTPUT LAYER                 │
│  - Visualizations                   │
│  - BRSR Reports                     │
│  - Data Export                      │
└─────────────────────────────────────┘
```

## Components

### 1. Data Loader
- Reads CSV files
- Validates structure
- Handles missing values

### 2. Emission Calculator
- Maps activities to factors
- Performs calculations
- Classifies by scope

### 3. Analytics Engine
- Descriptive statistics
- Sector comparisons
- Trend analysis

### 4. Visualization Generator
- Matplotlib/Seaborn charts
- Multi-panel dashboards
- Export to PNG

### 5. Report Generator
- BRSR-formatted text
- Summary statistics
- Excel exports

## Technology Stack

- **Language:** Python 3.8+
- **Data:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Export:** OpenPyXL
- **Platform:** Google Colab (optional)

## Design Principles

1. **Simplicity:** Minimal dependencies
2. **Modularity:** Loosely coupled components
3. **Extensibility:** Easy to add features
4. **Accessibility:** Works on any device
5. **Transparency:** Open-source, clear methodology

---

For technical details, see source code: `carbonsync.py`
