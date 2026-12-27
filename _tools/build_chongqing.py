"""Build the About background from a local OpenFreeMap snapshot, without network access."""

import sys
from pathlib import Path

import numpy as np
import pyogrio
import shapely as geo
from pyproj import Transformer


OUTPUT = Path(__file__).resolve().parents[1] / "assets/images/chongqing-roads.svg"
project = Transformer.from_crs(4326, 3857, always_xy=True).transform
WEST, SOUTH = project(105.604, 29.076)
EAST, NORTH = project(107.576, 30.144)
WIDTH = 5600
SCALE = WIDTH / (EAST - WEST)
HEIGHT = round((NORTH - SOUTH) * SCALE)
# Low to high, in SVG units. Bridges and tunnels inherit their road's style.
ROADS = {
    "tertiary": (3.2, 0.62),
    "secondary": (3.65, 0.69),
    "primary": (4.2, 0.77),
    "trunk": (4.9, 0.85),
    "motorway": (5.8, 0.94),
}


def to_canvas(xy):
    return np.column_stack((xy[:, 0] - WEST, NORTH - xy[:, 1])) * SCALE


def read_tiles(root):
    roads = {kind: [] for kind in ROADS}
    water = []
    for x in range(1624, 1636):
        for y in range(844, 851):
            tile = root / "11" / str(x) / f"{y}.pbf"
            streets = pyogrio.read_dataframe(tile, layer="transportation", columns=["class"])
            areas = pyogrio.read_dataframe(tile, layer="water", columns=[])
            if streets.empty or areas.empty or streets.crs.to_epsg() != 3857 or areas.crs != streets.crs:
                raise ValueError(f"Check the layers and projection of {tile}")
            water.extend(areas.geometry)
            for kind, line in zip(streets["class"], streets.geometry):
                if kind in roads:
                    clipped = geo.clip_by_rect(line, WEST, SOUTH, EAST, NORTH)
                    if not clipped.is_empty:
                        roads[kind].extend(geo.get_parts(clipped))
    return roads, water


def path(coords, closed=False):
    xy = np.rint(coords).astype(int)
    changes = np.diff(xy[:-1] if closed else xy, axis=0)
    pairs = " ".join(f"{dx} {dy}" for dx, dy in changes if dx or dy)
    # A short clipped road can round to one point. Keep its round cap at the edge.
    if not pairs:
        pairs = "0 0"
    return f"M{xy[0, 0]} {xy[0, 1]}l" + pairs.replace(" -", "-") + ("z" if closed else "")


def shorelines(water):
    # Remove tile seams before simplifying. Keep island rings with their outer shore.
    merged = geo.union_all(water, grid_size=0.01)
    cropped = geo.intersection(merged, geo.box(WEST, SOUTH, EAST, NORTH))
    surface = geo.transform(cropped, to_canvas)
    surface = geo.set_precision(geo.simplify(surface, 0.7), 0.5)
    for polygon in geo.get_parts(surface):
        yield "".join(path(geo.get_coordinates(ring) * 2, closed=True)
                      for ring in geo.get_rings(polygon))


def streets(lines):
    # Merge by road class before simplification so structural changes do not split a route.
    merged = geo.line_merge(geo.multilinestrings(lines))
    simplified = geo.simplify(geo.transform(merged, to_canvas), 1.05, preserve_topology=False)
    for line in geo.get_parts(simplified):
        yield path(geo.get_coordinates(line))


def paths(parts):
    batch = ""
    for part in parts:
        batch += part
        if len(batch) >= 24000:
            yield f'    <path d="{batch}"/>'
            batch = ""
    if batch:
        yield f'    <path d="{batch}"/>'


def build(root):
    roads, water = read_tiles(root)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}">',
        '  <title>Roads and waterways of metropolitan Chongqing</title>',
        '  <desc>Web Mercator, 105.604–107.576 E, 29.076–30.144 N. '
        'Data © OpenStreetMap contributors (https://www.openstreetmap.org/copyright), '
        '© OpenMapTiles (https://openmaptiles.org/), via OpenFreeMap (https://openfreemap.org/), 2026-12-20.</desc>',
        '  <g id="water" transform="scale(.5)" fill="#87c3e8" opacity=".54" fill-rule="evenodd">',
        *paths(shorelines(water)),
        '  </g>',
        '  <g id="roads" fill="none" stroke="#496883" stroke-linecap="round" stroke-linejoin="round" opacity=".22">',
    ]
    for kind, (width, opacity) in ROADS.items():
        svg.append(f'  <g id="{kind}" stroke-width="{width}" opacity="{opacity}">')
        svg.extend(paths(streets(roads[kind])))
        svg.append('  </g>')
    svg.extend(['  </g>', '</svg>', ''])
    OUTPUT.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python _tools/build_chongqing.py TILE_ROOT")
    build(Path(sys.argv[1]))
