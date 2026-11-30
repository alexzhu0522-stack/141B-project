# Data Dictionary

## 1. Dataset Overview

**Dataset:** Listing of Active Businesses — City of Los Angeles

**Source:** https://data.lacity.org/Administration-Finance/Listing-of-Active-Businesses/6rrh-rzua/data_preview

**Reference Date:** November 29, 2026

**Unit of Observation:** Individual registered business location

**Processed Dataset:** `data/processed/active_businesses_processed.csv`

| Attribute | Description |
|---|---|
| Original observations | 634,397 |
| Processed observations | 483,152 |
| Original variables | 15 |
| Processed variables | 18 |
| Newly created variables | 9 |
| Removed variables | 6 |
| Geographic scope | Reported Los Angeles council districts 1–15 |
| Unique identifier | location_account |

## 2. Variable Definitions

### 2.1 Business Identification

| Variable | Data Type | Status | Description |
|---|---|---|---|
| location_account | String | Original | Unique identifier assigned to each registered business location. |
| business_name | String | Original | Reported name of the business. Multiple locations may share the same business name. |

### 2.2 Geographic Variables

| Variable | Data Type | Status | Description |
|---|---|---|---|
| street_address | String | Original | Reported street address of the business location. |
| city | String | Modified | Reported city or postal locality, standardized to uppercase with surrounding whitespace removed. |
| zip_code | String | Original | Original reported ZIP code. |
| council_district | Integer | Modified | Reported Los Angeles council district, restricted to values 1–15. |
| zip5 | String | New | Standardized five-digit ZIP code created for geographic aggregation. |
| latitude | Float | New | Numerical latitude extracted from the original geographic dictionary. |
| longitude | Float | New | Numerical longitude extracted from the original geographic dictionary. |
| coordinate_valid | Boolean | New | Indicates whether the latitude and longitude passed global and regional coordinate screening. |

### 2.3 Industry Variables

| Variable | Data Type | Status | Description |
|---|---|---|---|
| naics | String | Original | Reported North American Industry Classification System code. |
| primary_naics_description | String | Original | Reported description of the detailed industry classification. |
| naics_sector | String | New | Broad industry sector code derived from the first two digits of the NAICS code, with related sector prefixes combined where applicable. |
| industry_sector | String | New | Descriptive industry sector name. Missing and unmapped classifications are labeled as Unknown. |

### 2.4 Temporal Variables

| Variable | Data Type | Status | Description |
|---|---|---|---|
| location_start_date | Datetime | Modified | Reported business location start date converted into datetime format. |
| establishment_year | Integer | New | Year extracted from the reported location start date. |
| future_start_date | Boolean | New | Indicates whether the reported location start date occurs after the reference date of November 29, 2026. |
| business_age_years | Float | New | Approximate elapsed years since the reported location start date, calculated relative to the reference date. Future-dated records are assigned missing values. |

## 3. Removed Variables

| Variable | Reason for Removal |
|---|---|
| location_1 | Replaced by numerical latitude, longitude, and a coordinate validity indicator. |
| mailing_address | Not required for analysis of registered business locations. |
| mailing_city | Not required for analysis of registered business locations. |
| mailing_zip_code | Not required for analysis of registered business locations. |
| location_description | Not necessary for the selected research questions. |
| dba_name | Alternative business name not required for the selected research questions. |

All removed variables remain available in the raw dataset.

## 4. Remaining Missing Values

| Variable | Missing Count | Missing Percentage |
|---|---:|---:|
| latitude | 50,311 | 10.41% |
| longitude | 50,311 | 10.41% |
| naics | 44,132 | 9.13% |
| primary_naics_description | 44,132 | 9.13% |
| naics_sector | 44,132 | 9.13% |
| business_age_years | 38 | 0.01% |
| zip5 | 34 | 0.01% |
| city | 4 | Less than 0.01% |

All remaining variables contain no missing values.

Additionally, 48,995 records (10.14%) are classified as Unknown under industry_sector due to missing or unmapped NAICS classifications.

Missing values are intentionally retained to preserve observations that remain useful for other analyses.

## 5. Data Usage Guidelines

| Analysis | Recommended Variables | Considerations |
|---|---|---|
| Business identification | location_account | Use as the unique identifier and database primary key. |
| Council district analysis | council_district | All processed observations can be included. |
| ZIP code analysis | zip5 | Exclude missing ZIP codes and consider potential geographic inconsistencies. |
| Coordinate-based mapping | latitude, longitude, coordinate_valid | Include only records where coordinate_valid is True. |
| Industry composition | industry_sector, naics_sector | Account for the Unknown category when interpreting results. |
| Temporal establishment patterns | establishment_year, location_start_date | Exclude future-dated records from historical analysis. |
| Business location age | business_age_years | Exclude missing age values. |
| Commercial development patterns | Geographic, industry, and temporal variables | Combine relevant variables to identify potential indicators of established and emerging commercial areas. |

Avoid removing all observations containing missing values. Filtering should depend on the requirements of each individual analysis.

Identifier and classification variables, including location_account, zip_code, zip5, naics, and naics_sector, should be preserved as text when importing the dataset into a database.

## 6. Dataset Limitations

- The dataset contains currently active business registrations rather than a complete historical record of all business openings and closures.
- Each observation represents a registered business location rather than necessarily a unique company or physical storefront.
- Historical establishment patterns are subject to survivorship bias because businesses that are no longer active may be absent.
- Coordinate screening identifies geographically plausible coordinates but does not independently verify their accuracy or exact location within Los Angeles.
- Standardized ZIP codes are validated by format but are not independently verified against geographic boundaries.
- Some industry classifications are missing, unmapped, or based on historical NAICS classifications.
- Future start dates may represent planned establishments or reporting inconsistencies.
- Business age represents elapsed time since the reported location start date rather than verified continuous business operation.
- The 2026 observations represent an incomplete calendar year.
- The dataset can support exploratory identification of potential emerging commercial areas but cannot independently establish future commercial growth or development.

## 7. Data Validation

The processed dataset was validated to ensure:

- Unique and nonmissing location account identifiers.
- Retention of all observations meeting the council district selection criteria.
- Consistency of geographic, industry, and temporal transformations.
- Preservation of dataset dimensions, column names, missing-value counts, and all data values following CSV export and reimport.

The final validated dataset contains 483,152 observations and 18 variables.

