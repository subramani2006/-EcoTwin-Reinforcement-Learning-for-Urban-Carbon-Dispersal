
import xarray as xr

file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Missing values for each day
missing_per_day = co2.isnull().sum(dim=["lat", "lon"])

# Missing values for each geographical grid cell
missing_per_location = co2.isnull().sum(dim="time")

print("\n========== MISSING DATA ANALYSIS ==========")

print("\nTotal missing values:", int(co2.isnull().sum().values))

print("\nDays with most missing values:")
print(missing_per_day.sortby(missing_per_day, ascending=False).to_series().head(10))

print("\nDays with least missing values:")
print(missing_per_day.sortby(missing_per_day).to_series().head(10))

print("\nGrid cells with most missing values:")
print(missing_per_location.to_series().sort_values(ascending=False).head(10))

print("\nGrid cells with least missing values:")
print(missing_per_location.to_series().sort_values().head(10))

dataset.close()
