
import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt

# Load Jaipur CO2 dataset
file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Calculate average CO2 for each grid cell across 365 days
spatial_average = co2.mean(dim="time", skipna=True)

# Convert spatial results into a DataFrame
spatial_data = spatial_average.to_dataframe(
    name="average_co2"
).reset_index()

# Remove locations without any available observations
spatial_data = spatial_data.dropna(subset=["average_co2"])

print("\n========== SPATIAL EMISSIONS ANALYSIS ==========")

print("\nNumber of valid grid cells:", len(spatial_data))

print("\nOverall spatial statistics:")
print(spatial_data["average_co2"].describe())

print("\nTOP 10 HIGH-EMISSION GRID CELLS:")
print(
    spatial_data.nlargest(10, "average_co2")[
        ["lat", "lon", "average_co2"]
    ].to_string(index=False)
)

print("\nTOP 10 LOW-EMISSION GRID CELLS:")
print(
    spatial_data.nsmallest(10, "average_co2")[
        ["lat", "lon", "average_co2"]
    ].to_string(index=False)
)

# Create spatial emissions map
plt.figure(figsize=(10, 7))

plot = plt.scatter(
    spatial_data["lon"],
    spatial_data["lat"],
    c=spatial_data["average_co2"],
    cmap="YlOrRd",
    s=35
)

plt.colorbar(plot, label="Average CO2 emissions (tonnes)")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Average Spatial CO2 Emissions - Jaipur (2021)")
plt.grid(alpha=0.2)

plt.tight_layout()

plt.savefig(
    "reports/figures/jaipur_spatial_emissions.png",
    dpi=300
)

plt.show()

dataset.close()
