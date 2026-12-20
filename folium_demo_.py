import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():


    return


@app.cell
def _():
    return


@app.cell
def _():
    import folium

    # Create an interactive map centered on Budapest
    budapest_map = folium.Map(
        location=[47.4979, 19.0402],
        zoom_start=13,
        tiles="OpenStreetMap"
    )

    # Create a group for famous landmarks
    landmarks = folium.FeatureGroup(name="Famous landmarks")

    # Add the Hungarian Parliament
    folium.Marker(
        location=[47.5073, 19.0450],
        popup="<b>Hungarian Parliament</b><br>One of Budapest's most famous landmarks.",
        tooltip="Hungarian Parliament",
        icon=folium.Icon(color="red")
    ).add_to(landmarks)

    # Add Heroes' Square
    folium.Marker(
        location=[47.5149, 19.0776],
        popup="<b>Heroes' Square</b><br>A famous historical square.",
        tooltip="Heroes' Square",
        icon=folium.Icon(color="blue")
    ).add_to(landmarks)

    # Add Chain Bridge
    folium.Marker(
        location=[47.4990, 19.0436],
        popup="<b>Chain Bridge</b><br>A historic bridge over the Danube.",
        tooltip="Chain Bridge",
        icon=folium.Icon(color="green")
    ).add_to(landmarks)

    landmarks.add_to(budapest_map)

    # Add a circle around the city center
    folium.Circle(
        location=[47.4979, 19.0402],
        radius=1000,
        color="purple",
        fill=True,
        fill_opacity=0.1,
        popup="Central Budapest"
    ).add_to(budapest_map)

    # Add a layer control
    folium.LayerControl().add_to(budapest_map)

    import marimo as mo

    mo.Html(
        f'<iframe srcdoc="{budapest_map.get_root().render().replace("&", "&amp;").replace(chr(34), "&quot;")}" '
        'width="100%" height="600" style="border:none;"></iframe>'
    )
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


if __name__ == "__main__":
    app.run()
