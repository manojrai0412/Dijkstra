# Dijkstra

# Nepal Dijkstra – shortest paths with GIS

```bash
pip install -r requirements.txt

# Offline demo: major Nepali cities and highways
python main.py --from Kathmandu --to Dhangadhi
python main.py --from Pokhara --to Biratnagar

# Real OpenStreetMap roads (internet required)
python main.py --mode osm --place "Kathmandu, Nepal" \
    --from "Boudhanath Stupa, Kathmandu" --to "Pashupatinath Temple, Kathmandu"
```

Outputs go to `output/`: `route.geojson` (open in QGIS) and `route_map.html` (interactive Leaflet map).

- `dijkstra.py` – own heap-based Dijkstra
- `gis_utils.py` – haversine, GeoDataFrames, UTM 45N length, folium map
- `nepal_demo_network.py` – built-in city/highway graph
- `osm_network.py` – OSMnx loader + geocoding/nearest-node snapping
