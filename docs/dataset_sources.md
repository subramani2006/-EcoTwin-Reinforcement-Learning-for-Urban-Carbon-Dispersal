
# EcoTwin - Dataset Research and Selection

## 1. Selected Study City

Jaipur, Rajasthan, India.

## 2. Primary Dataset

Dataset: CHETNA-Road CO2 Emissions

Study year: 2021

File: co2_emission.nc

Format: NetCDF (.nc)

Variable: co2

Unit: Tonnes (as stated in dataset metadata)

Source: CHETNA-Road research dataset

## 3. Dataset Structure

Time dimension: 365 days

Latitude dimension: 50

Longitude dimension: 45

Total grid cells: 2,250

Total observations: 821,250

Spatial data is represented using latitude and longitude coordinates.

## 4. Data Quality Analysis

Total observations: 821,250

Available observations: 507,715

Missing observations: 313,535

Missing percentage: 38.18%

Minimum CO2 value: 0.002591

Maximum CO2 value: 3.835491

Mean CO2 value: 0.861534

Negative values: 0

Zero values: 0

## 5. Grid Coverage Analysis

Completely available grid cells: 1,391

Completely missing grid cells: 859

Partially available grid cells: 0

Complete spatial coverage: 61.82%

## 6. Important Findings

1. Every day contains exactly 859 missing values.
2. Some grid cells contain valid observations for all 365 days.
3. Other grid cells have no observations throughout the year.
4. No partially missing grid cells were identified.
5. The spatial coverage map shows a concentrated central region of available data.

## 7. Initial Decision

The 1,391 completely available grid cells
will be considered candidate locations for
the initial EcoTwin simulation.

Missing values will not automatically be
replaced with zero.

Further investigation of the dataset's
spatial coverage and methodology is required.

## 8. Source References

CHETNA-Road research paper and dataset:

https://doi.org/10.6084/m9.figshare.28330067

## 9. Supplementary Dataset

ERA5 weather data is being considered
for temperature and wind-related variables.

Its suitability and spatial alignment
will be investigated separately.


## 10. Exploratory Data Analysis

### Daily Emissions Analysis

- Number of daily observations: 365
- Mean daily spatial average: 0.861534 tonnes
- Standard deviation: 0.086084 tonnes
- Minimum daily spatial average: 0.597878 tonnes
- Maximum daily spatial average: 0.998453 tonnes
- Highest average emission date: 27 December 2021
- Lowest average emission date: 5 September 2021

### Spatial Emissions Analysis

- Valid grid cells analysed: 1,391
- Mean spatial average: 0.861534 tonnes
- Minimum grid-cell average: 0.004047 tonnes
- Maximum grid-cell average: 2.535012 tonnes

### Outlier Analysis

The Interquartile Range (IQR) method was applied
to the average emissions of the 1,391 valid grid cells.

- Q1: 0.387397
- Q3: 1.274745
- IQR: 0.887349
- Lower boundary: -0.943627
- Upper boundary: 2.605769
- Potential outliers detected: 0

No spatial-average outliers were detected using
the selected IQR method. This does not establish
that individual daily observations contain no outliers.

## 11. Data Preprocessing

The original NetCDF dataset was processed using
Python and xarray.

### Preprocessing Steps

1. Loaded the original Jaipur CO2 dataset.
2. Counted valid daily observations for each grid cell.
3. Selected grid cells containing all 365 daily observations.
4. Excluded grid cells with no valid observations.
5. Converted the selected data into tabular format.
6. Saved the processed dataset as a CSV file.

### Processed Dataset

File: jaipur_co2_complete.csv

Location: data/processed/

Rows: 507,715

Columns: 4

Columns:
- time
- lat
- lon
- co2

Complete grid cells: 1,391

Days: 365

Missing values: 0

Duplicate records: 0

## 12. Processed Dataset Validation

The saved CSV file was independently reopened
and validated using Python and Pandas.

Validation results:

- Total records: 507,715
- Unique dates: 365
- Unique grid cells: 1,391
- Missing values: 0
- Duplicate records: 0
- Minimum records per day: 1,391
- Maximum records per day: 1,391

All implemented validation checks passed.

## 13. Preprocessing Decision

Only grid cells with complete daily observations
were retained for the initial EcoTwin dataset.

Missing observations were not replaced with zero
or artificially generated values.

The original NetCDF dataset was preserved
in its raw data directory.

The processed CSV will serve as the initial
emissions input for the Urban Digital Twin.
