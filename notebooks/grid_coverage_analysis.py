
import xarray as xr

file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Count available observations for every geographical cell
valid_days = co2.notnull().sum(dim="time")

total_days = co2.sizes["time"]

# Classify geographical cells
complete_cells = int((valid_days == total_days).sum().values)

empty_cells = int((valid_days == 0).sum().values)

partial_cells = int(
    ((valid_days > 0) & (valid_days < total_days)).sum().values
)

print("\n========== GRID COVERAGE ANALYSIS ==========")

print("Total grid cells:", valid_days.size)

print("Completely available cells:", complete_cells)

print("Completely missing cells:", empty_cells)

print("Partially available cells:", partial_cells)

print("\nTotal available days per cell:")
print("Maximum:", int(valid_days.max().values))
print("Minimum:", int(valid_days.min().values))
print("Average:", float(valid_days.mean().values))

dataset.close()
