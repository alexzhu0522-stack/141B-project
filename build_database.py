import pandas as pd
import sqlite3


df = pd.read_csv("data/processed/active_businesses_processed.csv.gz",
                 dtype={"zip_code": str, "zip5": str, "naics": str,
                        "naics_sector": str, "council_district": str})

con = sqlite3.connect("la_business.db")
con.execute("PRAGMA foreign_keys = ON")
con.executescript("""
DROP TABLE IF EXISTS businesses;
DROP TABLE IF EXISTS naics_codes;
CREATE TABLE naics_codes (
  naics TEXT PRIMARY KEY,
  primary_naics_description TEXT,
  naics_sector TEXT,
  industry_sector TEXT
);
CREATE TABLE businesses (
  location_account TEXT PRIMARY KEY NOT NULL,
  business_name TEXT, street_address TEXT, city TEXT,
  zip_code TEXT, zip5 TEXT, council_district TEXT,
  naics TEXT REFERENCES naics_codes(naics),
  location_start_date TEXT, establishment_year INTEGER,
  business_age_years REAL, future_start_date INTEGER,
  latitude REAL, longitude REAL, coordinate_valid INTEGER
);
""")

naics = (df.dropna(subset=["naics"])
           [["naics","primary_naics_description","naics_sector","industry_sector"]]
           .drop_duplicates("naics"))
naics.to_sql("naics_codes", con, if_exists="append", index=False)

biz_cols = ["location_account","business_name","street_address","city",
            "zip_code","zip5","council_district","naics","location_start_date",
            "establishment_year","business_age_years","future_start_date",
            "latitude","longitude","coordinate_valid"]
b = df[biz_cols].copy()
for c in ["future_start_date","coordinate_valid"]:
    b[c] = b[c].map({True:1, False:0, "True":1, "False":0})
b.to_sql("businesses", con, if_exists="append", index=False)

con.execute("CREATE INDEX idx_biz_zip ON businesses(zip5)")
con.execute("CREATE INDEX idx_biz_naics ON businesses(naics)")
con.execute("CREATE INDEX idx_biz_district ON businesses(council_district)")
con.commit()
