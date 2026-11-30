Data Source

City of Los Angeles — Listing of Active Businesses

https://data.lacity.org/Administration-Finance/Listing-of-Active-Businesses/6rrh-rzua/data_preview

The data were acquired through the Socrata API using limit-offset pagination.

Dataset

Observations

Variables

Raw dataset

634,397

15

Processed dataset

483,152

18

The processed dataset is restricted to registered business locations within reported Los Angeles council districts 1–15.

Repository Structure

141B-project/
├── README.md
├── .gitignore
├── data_acquisition.ipynb
├── data_processing.ipynb
├── data_dictionary.md
└── data/
    ├── raw/
    │   └── active_businesses_raw.csv.gz
    └── processed/
        └── active_businesses_processed.csv.gz

Data Access

Both datasets are stored using lossless GZIP compression to comply with GitHub's file size limit.

Option 1: Decompress the datasets

Run the following commands from the repository's main directory:

gzip -dk data/raw/active_businesses_raw.csv.gz
gzip -dk data/processed/active_businesses_processed.csv.gz

These commands restore the original CSV files while preserving the compressed versions.

The existing acquisition and processing notebooks use uncompressed CSV file paths.

The uncompressed CSV files are excluded from version control through .gitignore.

Option 2: Read compressed datasets directly in Python

Pandas supports reading GZIP-compressed CSV files without manual decompression.

import pandas as pd

df = pd.read_csv(
    "data/processed/active_businesses_processed.csv.gz",
    dtype={
        "location_account": str,
        "zip_code": str,
        "zip5": str,
        "naics": str,
        "naics_sector": str,
        "coordinate_valid": bool,
        "future_start_date": bool
    },
    parse_dates=["location_start_date"],
    keep_default_na=False,
    na_values=[""]
)

The processed dataset is ready for database integration, analysis, and visualization.

Refer to data_dictionary.md for variable definitions, data types, missing values, recommended usage, and dataset limitations.