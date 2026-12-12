"""GIS helpers: distance, GeoDataFrames, GeoJSON and interactive map export."""
import math
import geopandas as gpd
from shapely.geometry import LineString, Point

NEPAL_CRS = "EPSG:4326"          # WGS84 lat/lon
NEPAL_UTM = "EPSG:32645"         # UTM 45N, metric CRS covering most of Nepal


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def route_to_gdf(coords_lonlat):
    """coords_lonlat: list of (lon, lat). Returns a one-row GeoDataFrame with
    the line and its geodesic-projected length in km (via UTM reprojection)."""
    line = LineString(coords_lonlat)
    gdf = gpd.GeoDataFrame({"name": ["shortest_route"]}, geometry=[line], crs=NEPAL_CRS)
    gdf["length_km"] = gdf.to_crs(NEPAL_UTM).length / 1000
    return gdf


def points_to_gdf(names, coords_lonlat):
    return gpd.GeoDataFrame(
        {"name": names}, geometry=[Point(c) for c in coords_lonlat], crs=NEPAL_CRS
    )


def save_map(route_coords, stop_names, stop_coords, all_edges, out_html):
    import folium
    lat0 = sum(c[1] for c in route_coords) / len(route_coords)
    lon0 = sum(c[0] for c in route_coords) / len(route_coords)
    m = folium.Map(location=[lat0, lon0], zoom_start=7, tiles="OpenStreetMap")
    for a, b in all_edges:  # background network
        folium.PolyLine([(a[1], a[0]), (b[1], b[0])], color="#999", weight=2, opacity=.6).add_to(m)
    folium.PolyLine([(y, x) for x, y in route_coords], color="red", weight=5).add_to(m)
    for n, (x, y) in zip(stop_names, stop_coords):
        folium.Marker((y, x), tooltip=n).add_to(m)
    m.save(out_html)
