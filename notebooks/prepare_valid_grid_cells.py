
import xarray as xr
import pandas as pd

# 1. Load original Jaipur CO2 dataset
file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

print("\n========== VALID GRID CELL PREPARATION ==========")

# 2. Convert latitude-longitude combinations into individual grid cells
stacked_co2 = co2.stack(grid_cell=("lat", "lon"))

# 3. Identify grid cells with valid data for all 365 days
complete_mask = stacked_co2.notnull().all(dim="time")

# 4. Select only complete grid cells
clean_data = stacked_co2.sel(grid_cell=complete_mask)

# 5. Display validation information
print("\nOriginal grid cells:", co2.sizes["lat"] * co2.sizes["lon"])

print("Complete grid cells:", int(complete_mask.sum().values))

print("Processed dimensions:", clean_data.shape)

print(
    "Missing values after selection:",
    int(clean_data.isnull().sum().values)
)

# 6. Convert the selected data into a DataFrame
processed_df = clean_data.to_dataframe(
    name="co2"
).reset_index()

# 7. Remove the additional grid_cell identifier column if present
if "grid_cell" in processed_df.columns:
    processed_df = processed_df.drop(columns=["grid_cell"])

# 8. Save processed data
output_path = "data/processed/jaipur_co2_complete.csv"

processed_df.to_csv(output_path, index=False)

print("\nProcessed dataset saved to:", output_path)

print("\nProcessed dataset shape:", processed_df.shape)

print("\nMissing values in CSV:")
print(processed_df.isnull().sum())

print("\nFirst five rows:")
print(processed_df.head())

dataset.close()
