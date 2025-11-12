import os

# Paths
DATA_DIR = "data"
OUTPUT_DIR = os.path.join(DATA_DIR, "outputs")

# API Keys
GOOGLE_API_KEY = "AIzaSyCZ4vmfKLCVaI8AQCecPC4bVIuOHMmcQD8"

# Common columns for provider data
PROVIDER_COLUMNS = [
    "ZIP Code", "NPI", "First Name", "Last Name",
    "Address", "City", "State", "Postal Code",
    "Telephone Number", "Taxonomy"
]

# Specialties of interest
SPECIALTIES = ["Otolaryngology", "Pediatric Otolaryngology", "Audiology"]
