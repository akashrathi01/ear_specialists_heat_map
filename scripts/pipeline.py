import pandas as pd
import requests

uszips = pd.read_csv('/content/drive/MyDrive/HIFLA/uszips.csv')

# Los Angeles County

la_zips = list(uszips.loc[uszips.county_fips == int(6037)]['zip'])
la_zips[0]

# Define columns for final DataFrame
columns = [
    "ZIP Code", "NPI", "First Name", "Last Name",
    "Address", "City", "State", "Postal Code",
    "Telephone Number", "Taxonomy"
]

# List to collect all provider records
records = []

# Loop through ZIP codes and specialties
for zip_code in lac_zips:
    for specialty in ['Otolaryngology', 'Pediatric Otolaryngology', 'Audiology']:
        url = (
            f"https://npiregistry.cms.hhs.gov/api/?"
            f"taxonomy_description={specialty}&state=CA&postal_code={zip_code}&version=2.1"
        )
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                for result in data["results"]:
                    npi = result.get("number", "")
                    basic_info = result.get("basic", {})
                    address_info = result.get("addresses", [{}])[0]
                    taxonomy_info = result.get("taxonomies", [{}])[0]

                    records.append({
                        "ZIP Code": zip_code,
                        "NPI": npi,
                        "First Name": basic_info.get("first_name", ""),
                        "Last Name": basic_info.get("last_name", ""),
                        "Address": address_info.get("address_1", ""),
                        "City": address_info.get("city", ""),
                        "State": address_info.get("state", ""),
                        "Postal Code": address_info.get("postal_code", ""),
                        "Telephone Number": address_info.get("telephone_number", ""),
                        "Taxonomy": taxonomy_info.get("desc", "")
                    })

# Create DataFrame once at the end
lac_data = pd.DataFrame(records, columns=columns)


# San Bernadino County

sb_zips = list(uszips.loc[uszips.county_fips == int(6071)]['zip'])
sb_zips[0]

# Define columns for final DataFrame
columns = [
    "ZIP Code", "NPI", "First Name", "Last Name",
    "Address", "City", "State", "Postal Code",
    "Telephone Number", "Taxonomy"
]

# List to collect records
records = []

# Loop through ZIP codes and specialties
for zip_code in sb_zips:
    for specialty in ['Otolaryngology', 'Pediatric Otolaryngology', 'Audiology']:
        url = (
            f"https://npiregistry.cms.hhs.gov/api/?"
            f"taxonomy_description={specialty}&postal_code={zip_code}&version=2.1"
        )
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                for result in data["results"]:
                    npi = result.get("number", "")
                    basic_info = result.get("basic", {})
                    address_info = result.get("addresses", [{}])[0]
                    taxonomy_info = result.get("taxonomies", [{}])[0]

                    records.append({
                        "ZIP Code": zip_code,
                        "NPI": npi,
                        "First Name": basic_info.get("first_name", ""),
                        "Last Name": basic_info.get("last_name", ""),
                        "Address": address_info.get("address_1", ""),
                        "City": address_info.get("city", ""),
                        "State": address_info.get("state", ""),
                        "Postal Code": address_info.get("postal_code", ""),
                        "Telephone Number": address_info.get("telephone_number", ""),
                        "Taxonomy": taxonomy_info.get("desc", "")
                    })

# Create the DataFrame once at the end
sb_data = pd.DataFrame(records, columns=columns)

sb_data['people_serving'] = 0

for i in range(sb_data.shape[0]):
    zip_code = int(str(sb_data['Postal Code'][i])[0:5])  # Use i instead of 0

    # Use vectorized operations to calculate the sum
    sb_data.at[i, 'people_serving'] = uszips.loc[(uszips['zip'] >= zip_code - 2) & (uszips['zip'] <= zip_code + 2), 'population'].sum()

sb_data = sb_data.drop_duplicates(subset='NPI')
sb_data.to_excel("/content/drive/MyDrive/HIFLA/sb_data.xlsx")

# Riverside County

riverside_zips = list(uszips.loc[uszips.county_fips == int(6065)]['zip'])
riverside_zips[0]

riverside_data['people_serving'] = 0

for i in range(riverside_data.shape[0]):
    zip_code = int(str(riverside_data['Postal Code'][i])[0:5])  # Use i instead of 0

    # Use vectorized operations to calculate the sum
    riverside_data.at[i, 'people_serving'] = uszips.loc[(uszips['zip'] >= zip_code - 2) & (uszips['zip'] <= zip_code + 2), 'population'].sum()

riverside_data = riverside_data.drop_duplicates(subset='NPI')
riverside_data.to_excel("/content/drive/MyDrive/HIFLA/riverside_data.xlsx")

# Orange County
oc_zips = list(uszips.loc[uszips.county_fips == int(6059)]['zip'])
oc_zips[0]

# Define columns
columns = [
    "ZIP Code", "NPI", "First Name", "Last Name",
    "Address", "City", "State", "Postal Code",
    "Telephone Number", "Taxonomy"
]

# List to hold records
records = []

# Loop through ZIP codes and specialties
for zip_code in oc_zips:
    for specialty in ['Otolaryngology', 'Pediatric Otolaryngology', 'Audiology']:
        url = (
            f"https://npiregistry.cms.hhs.gov/api/?"
            f"taxonomy_description={specialty}&postal_code={zip_code}&version=2.1"
        )
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                for result in data["results"]:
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

# Create DataFrame once at the end
oc_data = pd.DataFrame(records, columns=columns)

oc_data['people_serving'] = 0

for i in range(oc_data.shape[0]):
    zip_code = int(oc_data['Postal Code'][i][0][0:5])

    # Use vectorized operations to calculate the sum
    oc_data.at[i, 'people_serving'] = uszips.loc[(uszips['zip'] >= zip_code - 2) & (uszips['zip'] <= zip_code + 2), 'population'].sum()


oc_data = oc_data.drop_duplicates(subset='NPI')
oc_data.to_excel("/content/drive/MyDrive/HIFLA/oc_data.xlsx")

# Ventura County

vc_zips = list(uszips.loc[uszips.county_fips == int(6111)]['zip'])
vc_zips[0]

# Define columns
columns = [
    "ZIP Code", "NPI", "First Name", "Last Name",
    "Address", "City", "State", "Postal Code",
    "Telephone Number", "Taxonomy"
]

# Temporary list to store rows
records = []

# Loop through ZIP codes and specialties
for zip_code in vc_zips:
    for specialty in ['Otolaryngology', 'Pediatric Otolaryngology', 'Audiology']:
        url = (
            f"https://npiregistry.cms.hhs.gov/api/?"
            f"taxonomy_description={specialty}&postal_code={zip_code}&version=2.1"
        )
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                for result in data["results"]:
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

# Convert to DataFrame
vc_data = pd.DataFrame(records, columns=columns)

vc_data.reset_index(inplace = True)
vc_data.drop(columns=['index'])
vc_data['people_serving'] = 0

for i in range(vc_data.shape[0]):
    zip_code = int(vc_data['Postal Code'][i][0][0:5])  # Use i instead of 0

    # Use vectorized operations to calculate the sum
    vc_data.at[i, 'people_serving'] = uszips.loc[(uszips['zip'] >= zip_code - 2) & (uszips['zip'] <= zip_code + 2), 'population'].sum()

vc_data = vc_data.drop_duplicates(subset='NPI')
vc_data.to_excel("/content/drive/MyDrive/HIFLA/vc_data.xlsx")

# FQHC

from geopy.geocoders import GoogleV3

# Replace 'YOUR_API_KEY' with your actual API key
geolocator = GoogleV3(api_key='AIzaSyCZ4vmfKLCVaI8AQCecPC4bVIuOHMmcQD8')

def geocode_address(address):
    location = geolocator.geocode(address)
    return (location.latitude, location.longitude) if location else None

fqhc = pd.read_excel('/content/drive/MyDrive/HIFLA/FQHCs.xlsx', skiprows=2)

lafqhc = fqhc.loc[fqhc['County'] =='Los Angeles County']
sbfqhc = fqhc.loc[fqhc['County'] =='San Bernardino County']
riversidefqhc = fqhc.loc[fqhc['County'] =='Riverside County']
ocfqhc = fqhc.loc[fqhc['County'] =='Orange County']
vcfqhc = fqhc.loc[fqhc['County'] =='Ventura County']

five_fqhc = pd.concat([lafqhc, sbfqhc, riversidefqhc, ocfqhc, vcfqhc], ignore_index=True,axis=0)

five_fqhc.reset_index(inplace = True)
five_fqhc.drop(columns=['index'])
five_fqhc['long_lat'] = None  # Initialize the column with None

for i in range(five_fqhc.shape[0]):
    address = f"{five_fqhc['Address'][i]}, {five_fqhc['City'][i]}, {five_fqhc['State'][i]} {five_fqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        five_fqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")


lafqhc.reset_index(inplace = True)
lafqhc.drop(columns=['index'])
lafqhc['long_lat'] = None  # Initialize the column with None

for i in range(lafqhc.shape[0]):
    address = f"{lafqhc['Address'][i]}, {lafqhc['City'][i]}, {lafqhc['State'][i]} {lafqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        lafqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")


sbfqhc.reset_index(inplace = True)
sbfqhc.drop(columns=['index'])
sbfqhc['long_lat'] = None  # Initialize the column with None

for i in range(sbfqhc.shape[0]):
    address = f"{sbfqhc['Address'][i]}, {sbfqhc['City'][i]}, {sbfqhc['State'][i]} {sbfqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        sbfqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")


riversidefqhc.reset_index(inplace = True)
riversidefqhc.drop(columns=['index'])
riversidefqhc['long_lat'] = None  # Initialize the column with None

for i in range(riversidefqhc.shape[0]):
    address = f"{riversidefqhc['Address'][i]}, {riversidefqhc['City'][i]}, {riversidefqhc['State'][i]} {riversidefqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        riversidefqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")



ocfqhc.reset_index(inplace = True)
ocfqhc.drop(columns=['index'])
ocfqhc['long_lat'] = None  # Initialize the column with None

for i in range(ocfqhc.shape[0]):
    address = f"{ocfqhc['Address'][i]}, {ocfqhc['City'][i]}, {ocfqhc['State'][i]} {ocfqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        ocfqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")



vcfqhc.reset_index(inplace = True)
vcfqhc.drop(columns=['index'])
vcfqhc['long_lat'] = None  # Initialize the column with None

for i in range(vcfqhc.shape[0]):
    address = f"{vcfqhc['Address'][i]}, {vcfqhc['City'][i]}, {vcfqhc['State'][i]} {vcfqhc['ZIP Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        vcfqhc.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")


import folium
from folium.plugins import HeatMap

# Function to add markers for each set of coordinates
def add_markers(map_obj, data, color):
    for index, row in data.iterrows():
        if row['long_lat']:
            popup_content = f"<b>Satellite Name:</b> {row['Satellite Name']}<br><b>Type:</b> {row['Site Type']}<br><b>Address:</b> {row['Address']}<br><b>City:</b> {row['City']}<br><b>State:</b> {row['State']}<br><b>Postal Code:</b> {row['ZIP Code']}<br> <b>Phone Number:</b> {row['Telephone']}"
            folium.Marker(row['long_lat'], popup=folium.Popup(popup_content, max_width=1000), icon=folium.Icon(color=color)).add_to(map_obj)

# Create a map centered at the first set of coordinates
map_center = five_fqhc['long_lat'].iloc[0] if five_fqhc['long_lat'].notnull().any() else (0, 0)
fqhc_map = folium.Map(location=map_center, zoom_start=12)

uszips['lat'].fillna(0, inplace=True)
uszips['lng'].fillna(0, inplace=True)
uszips['population'].fillna(0, inplace=True)

heat_data = [[row['lat'], row['lng'], row['population']] for index, row in uszips.loc[uszips['state_name']=='California'].iterrows()]
HeatMap(heat_data).add_to(fqhc_map)


add_markers(fqhc_map, lafqhc, 'blue')

add_markers(fqhc_map, sbfqhc, 'red')

add_markers(fqhc_map, riversidefqhc, 'green')

add_markers(fqhc_map, ocfqhc, 'orange')

add_markers(fqhc_map, vcfqhc, 'purple')

fqhc_map.save('/content/drive/MyDrive/HIFLA/fqhc_map.html')

fqhc_map

from IPython.display import HTML

# Specify the path to your HTML file
html_file_path = '/content/drive/MyDrive/HIFLA/fqhc_map.html'  # Replace with the actual path to your HTML file

# Read the content of the HTML file
with open(html_file_path, 'r') as file:
    html_content = file.read()

# Display the HTML content using an iframe
HTML(html_content)

# Map

import gmaps

# Replace 'YOUR_API_KEY' with your actual API key
gmaps.configure(api_key='AIzaSyCZ4vmfKLCVaI8AQCecPC4bVIuOHMmcQD8')

from geopy.geocoders import GoogleV3

# Replace 'YOUR_API_KEY' with your actual API key
geolocator = GoogleV3(api_key='AIzaSyCZ4vmfKLCVaI8AQCecPC4bVIuOHMmcQD8')

def geocode_address(address):
    location = geolocator.geocode(address)
    return (location.latitude, location.longitude) if location else None

lac_data.reset_index(inplace = True)
lac_data.drop(columns=['index'])

lac_data['long_lat'] = None  # Initialize the column with None

for i in range(lac_data.shape[0]):
    address = f"{lac_data['Address'][i]}, {lac_data['City'][i]}, {lac_data['State'][i]} {lac_data['Postal Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        lac_data.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")

sb_data.reset_index(inplace = True)
sb_data.drop(columns=['index'])
sb_data['long_lat'] = None  # Initialize the column with None

for i in range(sb_data.shape[0]):
    address = f"{sb_data['Address'][i]}, {sb_data['City'][i]}, {sb_data['State'][i]} {sb_data['Postal Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        sb_data.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")


riverside_data.reset_index(inplace = True)
riverside_data.drop(columns=['index'])
riverside_data['long_lat'] = None  # Initialize the column with None

for i in range(riverside_data.shape[0]):
    address = f"{riverside_data['Address'][i]}, {riverside_data['City'][i]}, {riverside_data['State'][i]} {riverside_data['Postal Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        riverside_data.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")

oc_data.reset_index(inplace = True)
oc_data.drop(columns=['index'])
oc_data['long_lat'] = None  # Initialize the column with None

for i in range(oc_data.shape[0]):
    address = f"{oc_data['Address'][i]}, {oc_data['City'][i]}, {oc_data['State'][i]} {oc_data['Postal Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        oc_data.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")

vc_data.reset_index(inplace = True)
vc_data.drop(columns=['index'])
vc_data['long_lat'] = None  # Initialize the column with None

for i in range(vc_data.shape[0]):
    address = f"{vc_data['Address'][i]}, {vc_data['City'][i]}, {vc_data['State'][i]} {vc_data['Postal Code'][i]}"
    long_lat = geocode_address(address)

    # Check if the geocoding was successful before assigning the result
    if long_lat:
        vc_data.at[i, 'long_lat'] = long_lat
    else:
        print(f"Geocoding failed for address: {address}")

import folium
from folium.plugins import HeatMap

# Function to add markers for each set of coordinates
def add_markers(map_obj, data, color):
    for index, row in data.iterrows():
        if row['long_lat']:
            popup_content = f"<b>Name:</b> {row['First Name']} {row['Last Name']}<br><b>Specialty:</b> {row['Taxonomy']}<br><b>Address:</b> {row['Address']}<br><b>City:</b> {row['City']}<br><b>State:</b> {row['State']}<br><b>Postal Code:</b> {row['Postal Code']}<br> <b>Phone Number:</b> {row['Telephone Number']}"
            folium.Marker(row['long_lat'], popup=folium.Popup(popup_content, max_width=1000), icon=folium.Icon(color=color)).add_to(map_obj)

# Create a map centered at the first set of coordinates
uszips['lat'].fillna(0, inplace=True)
uszips['lng'].fillna(0, inplace=True)
uszips['population'].fillna(0, inplace=True)

map_center = lac_data['long_lat'].iloc[0] if lac_data['long_lat'].notnull().any() else (0, 0)
npi_map = folium.Map(location=map_center, zoom_start=12)

heat_data = [[row['lat'], row['lng'], row['population']] for index, row in uszips.iterrows()]
HeatMap(heat_data).add_to(npi_map)

# Add markers for lac_data with blue color
add_markers(npi_map, lac_data, 'blue')

# Add markers for lac_data2 with red color
add_markers(npi_map, sb_data, 'red')

# Add markers for lac_data3 with green color
add_markers(npi_map, riverside_data, 'green')

# Add markers for lac_data4 with orange color
add_markers(npi_map, oc_data, 'orange')

# Add markers for lac_data5 with purple color
add_markers(npi_map, vc_data, 'purple')

# Save the map to an HTML file or display it
npi_map.save('/content/drive/MyDrive/HIFLA/npi_map.html')

npi_map