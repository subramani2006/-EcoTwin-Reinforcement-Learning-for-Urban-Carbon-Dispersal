
import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/raw/CO2_emissions/jaipur/co2_emission.nc"

dataset = xr.open_dataset(file_path)

co2 = dataset["co2"]

# Calculate average emissions for each grid cell
spatial_average = co2.mean(dim="time", skipna=True)

# Convert to DataFrame
data = spatial_average.to_dataframe(
    name="average_co2"
).dropna()

values = data["average_co2"]

# Calculate IQR boundaries
Q1 = values.quantile(0.25)
Q3 = values.quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify potential outliers
outliers = data[
    (values < lower_bound) | (values > upper_bound)
]

print("\n========== OUTLIER ANALYSIS ==========")

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower boundary:", lower_bound)
print("Upper boundary:", upper_bound)

print("\nTotal grid cells:", len(data))
print("Potential outliers:", len(outliers))

print("\nHighest potential outliers:")
print(outliers.sort_values(
    "average_co2", ascending=False
).head(10))

# Visualise the distribution
plt.figure(figsize=(10, 6))

plt.boxplot(values, orientation="vertical")
plt.ylabel("Average CO2 emissions (tonnes)")
plt.title("Boxplot of Spatial CO2 Emissions - Jaipur (2021)")
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "reports/figures/jaipur_emissions_outliers.png",
    dpi=300
)

plt.show()

dataset.close()
