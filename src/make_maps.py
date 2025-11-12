import folium
from folium.plugins import HeatMap

def add_markers(map_obj, data, color, popup_fields):
    """Add colored markers to a folium map."""
    for _, row in data.iterrows():
        if row["long_lat"]:
            popup = "<br>".join(f"<b>{k}:</b> {row[v]}" for k, v in popup_fields.items())
            folium.Marker(
                row["long_lat"],
                popup=folium.Popup(popup, max_width=1000),
                icon=folium.Icon(color=color)
            ).add_to(map_obj)

def create_heat_map(uszips, center=(34, -118), zoom_start=8):
    """Generate a base folium heat map for population."""
    uszips.fillna({"lat": 0, "lng": 0, "population": 0}, inplace=True)
    m = folium.Map(location=center, zoom_start=zoom_start)
    heat_data = [[r["lat"], r["lng"], r["population"]] for _, r in uszips.iterrows()]
    HeatMap(heat_data).add_to(m)
    return m
