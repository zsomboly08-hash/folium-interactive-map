import folium

# 1. Create a map centered on Budapest
budapest_map = folium.Map(
    location=[47.4979, 19.0402],
    zoom_start=13,
    tiles="OpenStreetMap"
)

# 2. Create a group for important landmarks
landmarks = folium.FeatureGroup(name="Famous landmarks")

# 3. Add the Hungarian Parliament
folium.Marker(
    location=[47.5073, 19.0450],
    popup="<b>Hungarian Parliament</b><br>One of Budapest's most famous landmarks.",
    tooltip="Hungarian Parliament",
    icon=folium.Icon(color="red", icon="info-sign")
).add_to(landmarks)

# 4. Add Heroes' Square
folium.Marker(
    location=[47.5149, 19.0776],
    popup="<b>Heroes' Square</b><br>A famous historical square.",
    tooltip="Heroes' Square",
    icon=folium.Icon(color="blue", icon="info-sign")
).add_to(landmarks)

# 5. Add Chain Bridge
folium.Marker(
    location=[47.4990, 19.0436],
    popup="<b>Chain Bridge</b><br>A historic bridge over the Danube.",
    tooltip="Chain Bridge",
    icon=folium.Icon(color="green", icon="info-sign")
).add_to(landmarks)

# 6. Add the landmark group to the map
landmarks.add_to(budapest_map)

# 7. Add a circle around the city center
folium.Circle(
    location=[47.4979, 19.0402],
    radius=1000,
    color="purple",
    fill=True,
    fill_opacity=0.1,
    popup="Central Budapest"
).add_to(budapest_map)

# 8. Add a layer control
folium.LayerControl().add_to(budapest_map)

# 9. Save the interactive map
budapest_map.save("budapest_interactive_map.html")

print("Interactive map created successfully!")
print("Open budapest_interactive_map.html in your browser.")