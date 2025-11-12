import pandas as pd

def load_us_zips(csv_path: str) -> pd.DataFrame:
    """Load U.S. ZIP code dataset."""
    return pd.read_csv(csv_path)

def get_county_zips(df: pd.DataFrame, county_fips: int) -> list:
    """Return a list of ZIPs for a given county FIPS code."""
    return list(df.loc[df["county_fips"] == county_fips, "zip"])
