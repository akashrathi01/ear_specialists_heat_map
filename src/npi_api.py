import requests

def fetch_npi_data(zip_code, specialty, state="CA"):
    """Fetch NPI registry data for a given ZIP and specialty."""
    url = (
        f"https://npiregistry.cms.hhs.gov/api/?"
        f"taxonomy_description={specialty}&state={state}&postal_code={zip_code}&version=2.1"
    )
    response = requests.get(url)
    if response.status_code != 200:
        return []
    data = response.json()
    return data.get("results", [])

