import pandas as pd
from src.npi_api import fetch_npi_data
from src.config import PROVIDER_COLUMNS, SPECIALTIES

def process_county(zip_codes, uszips, state="CA"):
    """Fetch NPI data for all specialties and ZIPs in a county."""
    records = []

    for zip_code in zip_codes:
        for specialty in SPECIALTIES:
            results = fetch_npi_data(zip_code, specialty, state)
            for result in results:
                basic = result.get("basic", {})
                address = result.get("addresses", [{}])[0]
                taxonomy = result.get("taxonomies", [{}])[0]

                records.append({
                    "ZIP Code": zip_code,
                    "NPI": result.get("number", ""),
                    "First Name": basic.get("first_name", ""),
                    "Last Name": basic.get("last_name", ""),
                    "Address": address.get("address_1", ""),
                    "City": address.get("city", ""),
                    "State": address.get("state", ""),
                    "Postal Code": address.get("postal_code", ""),
                    "Telephone Number": address.get("telephone_number", ""),
                    "Taxonomy": taxonomy.get("desc", "")
                })

    df = pd.DataFrame(records, columns=PROVIDER_COLUMNS)
    df["people_serving"] = df["Postal Code"].apply(lambda z: calc_population(z, uszips))
    return df.drop_duplicates(subset="NPI")

def calc_population(zip_code, uszips):
    """Estimate people served based on ±2 ZIP radius."""
    try:
        z = int(str(zip_code)[:5])
    except:
        return 0
    mask = (uszips["zip"] >= z - 2) & (uszips["zip"] <= z + 2)
    return uszips.loc[mask, "population"].sum()
