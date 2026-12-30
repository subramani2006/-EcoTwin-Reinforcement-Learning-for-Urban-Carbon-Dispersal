
import xarray as xr

# Path to Jaipur's original CO2 emissions dataset
file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

# Open the NetCDF dataset
dataset = xr.open_dataset(file_path)

print("\n========== DATASET OVERVIEW ==========")
print(dataset)

print("\n========== DIMENSIONS ==========")
print(dataset.dims)

print("\n========== COORDINATES ==========")
print(dataset.coords)

print("\n========== DATA VARIABLES ==========")
print(dataset.data_vars)

print("\n========== GLOBAL ATTRIBUTES ==========")
print(dataset.attrs)

# Close the dataset
dataset.close()
