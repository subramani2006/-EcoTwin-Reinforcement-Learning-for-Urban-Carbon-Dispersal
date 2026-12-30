
import xarray as xr
import numpy as np

file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

print("\n========== CO2 DATA QUALITY REPORT ==========")

print("\nTotal values:", co2.size)

print("\nMissing values:", int(co2.isnull().sum().values))

print("\nMinimum CO2:", float(co2.min(skipna=True).values))

print("\nMaximum CO2:", float(co2.max(skipna=True).values))

print("\nAverage CO2:", float(co2.mean(skipna=True).values))

print("\nNegative values:", int((co2 < 0).sum().values))

print("\nZero values:", int((co2 == 0).sum().values))

print("\n========== PERCENTILES ==========")

print(co2.quantile([0.25, 0.50, 0.75, 0.95]).values)

dataset.close()
