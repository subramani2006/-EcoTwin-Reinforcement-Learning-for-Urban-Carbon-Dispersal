
import pandas as pd

file_path = "data/processed/jaipur_co2_complete.csv"

# Load the saved processed CSV
df = pd.read_csv(file_path)

# Convert date column
df["time"] = pd.to_datetime(df["time"])

print("\n========== PROCESSED DATA VALIDATION ==========")

# Basic information
print("\nDataset shape:", df.shape)

print("Total records:", len(df))

print("Unique dates:", df["time"].nunique())

print("Unique grid cells:", df[["lat", "lon"]].drop_duplicates().shape[0])

print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
duplicates = df.duplicated(
    subset=["time", "lat", "lon"]
).sum()

print("\nDuplicate records:", duplicates)

# Check daily record count
daily_counts = df.groupby("time").size()

print("\nMinimum records per day:", daily_counts.min())
print("Maximum records per day:", daily_counts.max())

# Check CO2 value range
print("\nMinimum CO2:", df["co2"].min())
print("Maximum CO2:", df["co2"].max())
print("Mean CO2:", df["co2"].mean())

# Final validation
print("\n========== FINAL VALIDATION ==========")

if (
    len(df) == 507715
    and df["time"].nunique() == 365
    and df[["lat", "lon"]].drop_duplicates().shape[0] == 1391
    and df.isnull().sum().sum() == 0
    and duplicates == 0
    and daily_counts.min() == 1391
    and daily_counts.max() == 1391
):
    print("SUCCESS: Processed dataset passed all validation checks!")
else:
    print("WARNING: One or more validation checks failed.")
