"""
CarbonSync - Custom Emission Factors Example

Shows how to add and use custom emission factors.
"""

from carbonsync import BRSRAnalysisDashboard

def main():
    print("Custom Emission Factors Example")
    print("="*60)
    
    # Initialize dashboard
    dashboard = BRSRAnalysisDashboard()
    
    # Add custom emission factor for solar electricity
    print("\nAdding custom emission factor for solar electricity...")
    dashboard.add_emission_factor(
        activity='Solar Electricity',
        factor=0.05,  # Much lower than grid (0.82)
        unit='kWh',
        scope=2,
        source='Company solar array - measured',
        region='Maharashtra'
    )
    print("✓ Solar electricity factor added: 0.05 kgCO2e/kWh")
    
    # Add custom factor for electric vehicles
    print("\nAdding custom emission factor for EV fleet...")
    dashboard.add_emission_factor(
        activity='EV Fleet',
        factor=0.1,  # Lower than diesel (2.68)
        unit='km',
        scope=1,
        source='Company EV fleet measurement',
        region='India'
    )
    print("✓ EV fleet factor added: 0.1 kgCO2e/km")
    
    # Override default diesel factor with company-specific
    print("\nOverriding diesel factor with company measurement...")
    dashboard.update_emission_factor(
        activity='Diesel',
        factor=2.75,  # Slightly higher than default
        source='Company fuel analysis 2024'
    )
    print("✓ Diesel factor updated: 2.75 kgCO2e/liter")
    
    # Use regional grid factor
    print("\nSetting regional grid factor...")
    india_grid_factors = {
        'Northern': 0.91,
        'Western': 0.82,
        'Southern': 0.76,
        'Eastern': 0.95,
        'North-Eastern': 0.71
    }
    
    dashboard.update_emission_factor(
        activity='Electricity',
        factor=india_grid_factors['Southern'],
        source='CEA Southern Grid 2023'
    )
    print(f"✓ Electricity factor set to Southern region: {india_grid_factors['Southern']} kgCO2e/kWh")
    
    print("\n" + "="*60)
    print("Custom factors configured!")
    print("Now load your data and run analysis as usual.")
    print("="*60)

if __name__ == "__main__":
    main()
