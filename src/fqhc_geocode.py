import pandas as pd
from geopy.geocoders import GoogleV3
from src.config import GOOGLE_API_KEY

def geocode_address(address, geolocator):
    """Return (lat, lon) if found, else None."""
    location = geolocator.geocode(address)
    return (location.latitude, location.longitude) if location else None

def geocode_fqhc(fqhc_df):
    """Add lat/lon coordinates for each FQHC address."""
    geolocator = GoogleV3(api_key=GOOGLE_API_KEY)
    fqhc_df = fqhc_df.copy()
    fqhc_df["long_lat"] = None

    for i, row in fqhc_df.iterrows():
        address = f"{row['Address']}, {row['City']}, {row['State']} {row['ZIP Code']}"
        loc = geocode_address(address, geolocator)
        fqhc_df.at[i, "long_lat"] = loc
    return fqhc_df
