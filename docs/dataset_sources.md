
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
