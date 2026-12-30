
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np

file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Calculate the number of available days per grid cell
valid_days = co2.notnull().sum(dim="time")

# 1 = complete data, 0 = no data
coverage = (valid_days == 365).astype(int)

plt.figure(figsize=(10, 7))

plt.pcolormesh(
    dataset["lon"].values,
    dataset["lat"].values,
    coverage.values,
    shading="nearest",
    cmap="RdYlGn",
    vmin=0,
    vmax=1
)

plt.colorbar(
    label="Grid coverage (0 = Missing, 1 = Complete)"
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.title("Jaipur CO2 Dataset - Spatial Data Coverage (2021)")

plt.tight_layout()

plt.savefig(
    "reports/figures/jaipur_grid_coverage.png",
    dpi=300
)

plt.show()

dataset.close()
