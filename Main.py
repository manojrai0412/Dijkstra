import argparse
import os
from dijkstra import shortest_path
import gis_utils as gu


def run_demo(src, dst, out):
    from nepal_demo_network import build_graph, CITIES
    graph, coords = build_graph()
    for c in (src, dst):
        if c not in CITIES:
            raise SystemExit(f"Unknown city '{c}'. Choose from: {', '.join(sorted(CITIES))}")
    path, km = shortest_path(graph, src, dst)
    if path is None:
        raise SystemExit("No route found.")
    edges = {(coords[a], coords[b]) for a in graph for b, _ in graph[a] if a < b}
    return path, km, [coords[p] for p in path], path, edges, out

def run_osm(place, src, dst, out):
    from osm_network import load, geocode_nearest
    G, graph, coords = load(place)
    s, t = geocode_nearest(G, src), geocode_nearest(G, dst)
    path, km = shortest_path(graph, s, t)
    if path is None:
        raise SystemExit("No route found.")
    route = [coords[n] for n in path]
    edges = {(coords[u], coords[v]) for u in graph for v, _ in graph[u] if u < v}
    return path, km, route, [src, dst], edges, out
