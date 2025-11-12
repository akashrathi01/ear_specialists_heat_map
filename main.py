import os
from src.get_zip_codes import load_us_zips, get_county_zips
from src.process_county import process_county
from src.config import DATA_DIR, OUTPUT_DIR
from src.make_maps import create_heat_map, add_markers

uszips = load_us_zips(os.path.join(DATA_DIR, "uszips.csv"))

COUNTIES = {
    "Los Angeles": 6037,
    "San Bernardino": 6071,
    "Riverside": 6065,
    "Orange": 6059,
    "Ventura": 6111,
}

for name, fips in COUNTIES.items():
    zips = get_county_zips(uszips, fips)
    df = process_county(zips, uszips)
    out_path = os.path.join(OUTPUT_DIR, f"{name.lower().replace(' ', '_')}_data.xlsx")
    df.to_excel(out_path, index=False)
    print(f"Saved {name} data to {out_path}")
