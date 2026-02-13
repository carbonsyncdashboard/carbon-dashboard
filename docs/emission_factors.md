# Emission Factors Guide

## What Are Emission Factors?

An **emission factor** tells you how much CO2 equivalent (CO2e) is emitted per unit of activity.

**Formula:**
```
Emissions (tCO2e) = Activity Quantity × Emission Factor
```

**Example:**
- Electricity: 0.82 kgCO2e/kWh (India grid average)
- Using 1000 kWh → 1000 × 0.82 = 820 kgCO2e = 0.82 tCO2e

## Default Emission Factors

CarbonSync includes these pre-loaded factors:

### Energy

| Activity | Factor | Unit | Source |
|----------|--------|------|--------|
| Electricity (India) | 0.82 | kgCO2e/kWh | CEA 2023 |
| Diesel | 2.68 | kgCO2e/liter | IPCC 2006 |
| Petrol | 2.31 | kgCO2e/liter | IPCC 2006 |
| Natural Gas | 2.00 | kgCO2e/m3 | GHG Protocol |
| LPG | 1.51 | kgCO2e/kg | IPCC 2006 |
| Coal | 2400 | kgCO2e/tonne | IPCC 2006 |

### Transport

| Activity | Factor | Unit | Source |
|----------|--------|------|--------|
| Road Freight | 0.12 | kgCO2e/tonne-km | GHG Protocol |
| Rail Freight | 0.03 | kgCO2e/tonne-km | GHG Protocol |
| Air Freight | 0.60 | kgCO2e/tonne-km | GHG Protocol |

### Materials

| Activity | Factor | Unit | Source |
|----------|--------|------|--------|
| Paper | 0.91 | kgCO2e/kg | IPCC 2006 |
| Plastic | 2.10 | kgCO2e/kg | IPCC 2006 |
| Steel | 1.89 | kgCO2e/kg | IPCC 2006 |
| Cement | 0.83 | kgCO2e/kg | IPCC 2006 |

## Customizing Emission Factors

### Add New Factor

```python
from carbonsync import BRSRAnalysisDashboard

dashboard = BRSRAnalysisDashboard()

# Add custom factor
dashboard.add_emission_factor(
    activity='Solar Panel',
    factor=0.05,  # kgCO2e per kWh (much lower than grid)
    unit='kWh',
    scope=2,
    source='Company solar array measurement',
    region='Maharashtra'
)
```

### Override Default Factor

```python
# Use company-specific diesel factor
dashboard.update_emission_factor(
    activity='Diesel',
    factor=2.75,  # Higher than default
    source='Company fleet measurement'
)
```

### Regional Factors

```python
# Different regions have different grid factors
india_grid_factors = {
    'Northern': 0.91,
    'Western': 0.82,
    'Southern': 0.76,
    'Eastern': 0.95,
    'North-Eastern': 0.71
}

# Use region-specific
dashboard.update_emission_factor(
    activity='Electricity',
    factor=india_grid_factors['Southern'],
    source='CEA Regional Grid 2023'
)
```

## Understanding Scopes

### Scope 1: Direct Emissions
**You own or control the source**

Examples:
- Company vehicles burning diesel
- On-site generators
- Manufacturing furnaces

### Scope 2: Indirect Emissions (Energy)
**You purchase the energy**

Examples:
- Electricity from grid
- Purchased steam/heat
- Purchased cooling

### Scope 3: Other Indirect Emissions
**Value chain emissions**

Examples:
- Employee commuting
- Business travel
- Waste disposal
- Purchased goods

## Calculation Examples

### Example 1: Electricity

**Data:**
- Consumed: 1,500 kWh
- Factor: 0.82 kgCO2e/kWh

**Calculation:**
```
1,500 kWh × 0.82 kgCO2e/kWh = 1,230 kgCO2e = 1.23 tCO2e
```

### Example 2: Diesel

**Data:**
- Consumed: 200 liters
- Factor: 2.68 kgCO2e/liter

**Calculation:**
```
200 liters × 2.68 kgCO2e/liter = 536 kgCO2e = 0.536 tCO2e
```

### Example 3: Transport

**Data:**
- Freight: 5 tonnes over 100 km = 500 tonne-km
- Factor: 0.12 kgCO2e/tonne-km

**Calculation:**
```
500 tonne-km × 0.12 kgCO2e/tonne-km = 60 kgCO2e = 0.06 tCO2e
```

## Best Practices

### 1. Use Latest Factors
Update annually from:
- IPCC Guidelines
- GHG Protocol
- National emissions databases

### 2. Document Sources
Always note where factors came from:
```python
factor_metadata = {
    'value': 0.82,
    'source': 'CEA India 2023',
    'date_accessed': '2024-01-15',
    'url': 'https://cea.nic.in'
}
```

### 3. Company-Specific When Available
Supplier-specific > Industry average > Generic

### 4. Regional Specificity
Use local factors when possible:
- Grid electricity varies by region
- Transport varies by vehicle type
- Materials vary by production method

## Data Sources

### Official Sources

**India:**
- Central Electricity Authority (CEA) - Grid factors
- Bureau of Energy Efficiency (BEE)
- Ministry of Environment

**International:**
- IPCC 2006 Guidelines
- GHG Protocol (WRI/WBCSD)
- DEFRA (UK) conversion factors
- EPA (US) emission factors

### Online Databases

- https://ghgprotocol.org
- https://www.ipcc.ch
- https://www.gov.uk/government/collections/government-conversion-factors-for-company-reporting

## Uncertainty

Emission factors have uncertainty:

| Source | Typical Uncertainty |
|--------|-------------------|
| Direct measurement | ±5% |
| Industry average | ±15% |
| Generic factor | ±30% |

**Reduce uncertainty by:**
- Using supplier-specific data
- Regular measurement
- Third-party verification

## FAQs

**Q: Can I use international factors for India?**
A: For electricity, use India-specific. For fuels, IPCC factors are acceptable.

**Q: What if my activity isn't listed?**
A: Find closest match or add custom factor from reliable source.

**Q: How often should I update factors?**
A: Annually, or when methodology changes.

**Q: What's the difference between CO2 and CO2e?**
A: CO2e includes all greenhouse gases (methane, nitrous oxide, etc.) converted to CO2 equivalent.

---

For technical questions, see API Reference or contact support@carbonsync.org
