
import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt

# Load Jaipur CO2 dataset
file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Calculate daily average across available grid cells
daily_average = co2.mean(dim=["lat", "lon"], skipna=True)

# Convert results into a Pandas DataFrame
daily_data = daily_average.to_dataframe(name="daily_average_co2")

# Display summary statistics
print("\n========== DAILY CO2 EMISSIONS ANALYSIS ==========")

print("\nNumber of days:", len(daily_data))

print("\nDaily average statistics:")
print(daily_data["daily_average_co2"].describe())

print("\nHighest average emission day:")
print(daily_data["daily_average_co2"].idxmax())

print("\nLowest average emission day:")
print(daily_data["daily_average_co2"].idxmin())

# Plot daily average emissions
plt.figure(figsize=(12, 6))

plt.plot(
    daily_data.index,
    daily_data["daily_average_co2"],
    linewidth=1
)

plt.title("Daily Average CO2 Emissions - Jaipur (2021)")
plt.xlabel("Date")
plt.ylabel("Average CO2 emissions (tonnes)")
plt.grid(True, alpha=0.3)

plt.tight_layout()

plt.savefig(
    "reports/figures/jaipur_daily_emissions.png",
    dpi=300
)

plt.show()

dataset.close()
