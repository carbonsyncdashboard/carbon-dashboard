# Data Preparation Guide

Learn how to prepare your data for CarbonSync analysis.

## CSV File Format

### Required Columns

Your CSV file must have these **6 columns** (order doesn't matter):

| Column Name | Data Type | Format | Example |
|------------|-----------|---------|---------|
| Date | Date | YYYY-MM-DD | 2024-01-15 |
| Cost Center | Text | Any | Manufacturing |
| Activity Type | Text | Standardized* | Electricity |
| Quantity | Number | No commas | 1500 |
| Unit | Text | Standard units | kWh |
| Cost | Number | No currency symbol | 12000 |

*See Activity Types section below

### Template

```csv
Date,Cost Center,Activity Type,Quantity,Unit,Cost
2024-01-15,Manufacturing,Electricity,1500,kWh,12000
2024-01-16,Transport,Diesel,200,liters,18000
2024-01-17,Office,Natural Gas,300,m3,6000
```

## Activity Types (Standardized)

Use these **exact** activity names for automatic emission factor matching:

### Energy
- `Electricity` - Grid electricity (kWh)
- `Diesel` - Diesel fuel (liters)
- `Petrol` - Petrol/gasoline (liters)
- `Natural Gas` - Natural gas (m3 or kg)
- `LPG` - Liquefied petroleum gas (kg)
- `Coal` - Coal (tonnes)

### Transport
- `Road Freight` - Truck transport (tonne-km)
- `Air Freight` - Air cargo (tonne-km)
- `Rail Freight` - Train transport (tonne-km)
- `Employee Commute` - Staff travel (km)

### Materials
- `Paper` - Office paper (kg)
- `Plastic` - Plastic materials (kg)
- `Steel` - Steel/metal (kg)
- `Cement` - Cement (tonnes)

### Utilities
- `Water` - Municipal water (liters)
- `Waste` - Waste disposal (kg)

## Units Reference

### Energy Units
- Electricity: `kWh`, `MWh`
- Diesel/Petrol: `liters`, `gallons`
- Natural Gas: `m3`, `kg`
- LPG: `kg`, `liters`
- Coal: `tonnes`, `kg`

### Transport Units
- Freight: `tonne-km` (tonnes × kilometers)
- Commute: `km` (kilometers)

### Material Units
- Paper/Plastic: `kg`, `tonnes`
- Steel/Cement: `kg`, `tonnes`

### Water/Waste Units
- Water: `liters`, `m3`
- Waste: `kg`, `tonnes`

## Data Collection Tips

### From Utility Bills

**Electricity Bill:**
- Find: Total kWh consumed
- Date: Billing period end date
- Cost: Total amount paid

**Fuel Receipts:**
- Find: Liters purchased
- Date: Purchase date
- Cost: Total amount

### From Accounting Software

Export transactions with:
- Date column
- Department/cost center
- Expense category (map to Activity Type)
- Amount

Then manually add Quantity and Unit.

### From Purchase Orders

Track:
- Date of delivery
- Department receiving
- Item type
- Quantity and unit
- Cost

## Common Data Issues

### Issue 1: Inconsistent Activity Names

❌ **Wrong:**
```csv
Electricity
Electric
Power
Grid Power
```

✅ **Correct:**
```csv
Electricity
Electricity
Electricity
Electricity
```

### Issue 2: Numbers with Formatting

❌ **Wrong:**
```csv
Quantity,Cost
1,500,₹12,000
"1,500","12,000"
```

✅ **Correct:**
```csv
Quantity,Cost
1500,12000
1500,12000
```

### Issue 3: Inconsistent Date Formats

❌ **Wrong:**
```csv
1/15/2024
15-01-2024
15 Jan 2024
```

✅ **Correct:**
```csv
2024-01-15
2024-01-15
2024-01-15
```

### Issue 4: Mixed Units

❌ **Wrong:**
```csv
Activity Type,Quantity,Unit
Electricity,1500,kWh
Electricity,2,MWh
Electricity,1500000,Wh
```

✅ **Correct (convert to common unit):**
```csv
Activity Type,Quantity,Unit
Electricity,1500,kWh
Electricity,2000,kWh
Electricity,1500,kWh
```

## Data Quality Checklist

Before running CarbonSync, verify:

- [ ] All dates in YYYY-MM-DD format
- [ ] No commas in numbers
- [ ] No currency symbols in Cost column
- [ ] Activity Types match standard list
- [ ] Units are consistent within each activity
- [ ] No empty cells (except allowed nulls)
- [ ] File saved as CSV (not Excel)
- [ ] Column names match exactly

## Excel to CSV Conversion

### Method 1: Excel Export

1. Open your Excel file
2. File → Save As
3. Format: CSV (Comma delimited) (*.csv)
4. Save

⚠️ **Warning:** Excel may add extra formatting. After saving, open in text editor to verify.

### Method 2: Copy-Paste

1. Select all data including headers
2. Copy (Ctrl+C)
3. Open Notepad/TextEdit
4. Paste
5. Save as .csv file

## Sample Data Structure

### Small Organization (1 month)

```csv
Date,Cost Center,Activity Type,Quantity,Unit,Cost
2024-01-15,Office,Electricity,500,kWh,4000
2024-01-15,Office,Paper,20,kg,1000
2024-01-20,Office,Electricity,480,kWh,3840
2024-01-25,Office,Diesel,50,liters,4500
2024-01-30,Office,Electricity,510,kWh,4080
```

**Total rows:** 5-50 transactions

### Medium Organization (1 month)

```csv
Date,Cost Center,Activity Type,Quantity,Unit,Cost
2024-01-15,Manufacturing,Electricity,1500,kWh,12000
2024-01-15,Manufacturing,Diesel,200,liters,18000
2024-01-15,Transport,Diesel,150,liters,13500
2024-01-15,Office,Electricity,500,kWh,4000
...
```

**Total rows:** 50-500 transactions

### Large Organization (1 year)

Multiple cost centers, daily transactions
**Total rows:** 500-5000+ transactions

## Advanced: Cost Center Mapping

### Organizational Structure

```csv
Cost Center,Description
Manufacturing,Production floor
Transport,Logistics and delivery
Office,Administrative functions
R&D,Research and development
Warehouse,Storage and inventory
```

### Hierarchical Centers

```csv
Cost Center,Level 1,Level 2
Mfg-Assembly,Manufacturing,Assembly Line
Mfg-Packaging,Manufacturing,Packaging
Transport-Local,Transport,Local Delivery
Transport-Interstate,Transport,Interstate
```

## Emission Scope Assignment

CarbonSync automatically assigns scopes based on Activity Type:

| Activity Type | Scope | Rationale |
|--------------|-------|-----------|
| Diesel (vehicles) | 1 | Direct combustion |
| Natural Gas | 1 | Direct combustion |
| Electricity | 2 | Purchased energy |
| Employee Commute | 3 | Value chain |
| Waste Disposal | 3 | Value chain |

## Frequency Recommendations

### Daily Entry
- Large manufacturers
- Energy-intensive operations
- Real-time tracking needs

### Weekly Entry
- Medium-sized companies
- Regular operations
- Balanced effort/accuracy

### Monthly Entry
- Small businesses
- BRSR compliance focus
- Minimal admin burden

## Data Validation

### Automatic Checks

CarbonSync validates:
- Date format
- Numeric types for Quantity/Cost
- Activity Type against database
- Unit compatibility

### Manual Checks

Review for:
- Outliers (unusually high/low values)
- Seasonal patterns (expected variations)
- Missing periods (data gaps)
- Duplicate entries

## Testing Your CSV

### Quick Test

```python
import pandas as pd

# Load your CSV
df = pd.read_csv('your_data.csv')

# Check columns
print("Columns:", df.columns.tolist())
print("Expected: Date, Cost Center, Activity Type, Quantity, Unit, Cost")

# Check data types
print("\nData types:")
print(df.dtypes)

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Preview
print("\nFirst 5 rows:")
print(df.head())
```

### Expected Output

```
Columns: ['Date', 'Cost Center', 'Activity Type', 'Quantity', 'Unit', 'Cost']
✓ All required columns present!

Data types:
Date              object
Cost Center       object
Activity Type     object
Quantity         float64
Unit              object
Cost             float64
✓ Correct data types!

Missing values:
Date             0
Cost Center      0
Activity Type    0
Quantity         0
Unit             0
Cost             0
✓ No missing values!
```

## Getting Help

**Data preparation questions?**
- Check examples in `data/sample_data.csv`
- Review `examples/basic_usage.py`
- Ask on GitHub Discussions
- Email: support@carbonsync.org

---

**Ready with your data?** Proceed to the Getting Started Guide! 🚀
