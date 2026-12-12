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
