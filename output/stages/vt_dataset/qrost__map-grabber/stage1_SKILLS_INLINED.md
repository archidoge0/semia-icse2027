---
name: map-grabber
version: 1.1.2
description: Fetch OpenStreetMap vector data (streets, buildings) for an address and export to SVG, GeoPackage, or DXF for CAD/Rhino.
author: qrost
permissions:
  - shell:exec
---

# Map Grabber

Get site base maps from OpenStreetMap: provide an address, receive street network and optional building footprints as vector data (SVG, GeoPackage, or DXF) for use in CAD or Rhino.

## Dependencies

- `osmnx` (OSM data and graph; requires `geopandas`, `networkx`)
- `ezdxf` (optional; for DXF export)

**Setup:** OpenClaw does not install Python packages automatically. After installing this skill, run once: `pip install -r requirements.txt` (from the skill folder). If a script fails with `ModuleNotFoundError`, install the missing package (osmnx pulls geopandas; for DXF add ezdxf).

## Usage

### Grab map by address

**Parameters:**

- `address`: Address or place name (e.g. "SoHo, New York" or "123 Main St, Los Angeles").
- `--dist`: Radius in meters around the point (default 500).
- `--buildings`: Also download building footprints.
- `--svg`: Output path for SVG (street network plot).
- `--png`: Output path for PNG (same map as image; use for Telegram or preview).
- `--gpkg`: Output path for GeoPackage (streets and optionally buildings as layers).
- `--dxf`: Output path for DXF (requires ezdxf; for CAD/Rhino).

At least one of `--svg`, `--png`, `--gpkg`, or `--dxf` is required.

```bash
# PNG for Telegram + GeoPackage
python3 scripts/grab_map.py "Times Square, New York" --dist 400 --png site.png --gpkg site.gpkg

# With buildings and DXF
python3 scripts/grab_map.py "Shanghai Tower, Shanghai" --dist 500 --buildings --png site.png --gpkg site.gpkg --dxf site.dxf
```

Output: street network (and optionally buildings) in the requested formats.

## Sending images to Telegram

Used from the OpenClaw Telegram conversation. To show the user the map: run the script with **`--png <path>.png`** (e.g. `--png site.png`), then **send that PNG** to the conversation via the OpenClaw message/media tool. Use `--png` (not only `--svg`) when the user expects an image in chat.

**OpenClaw allowed paths:** The message tool only sends files from allowed dirs (`~/.openclaw/media/`, `~/.openclaw/agents/`, or `/tmp`). Use e.g. `--png ~/.openclaw/media/site.png` or `--png /tmp/site.png`; do not use the skill install directory or sending will fail.

**Agent behavior:** When the user asks for a site map, base map, or OSM map (by address or place name), **run the script directly** using `exec`: call `grab_map.py` with the given address, `--png <path>.png` with `<path>` under an allowed dir (and optional `--dist`, `--buildings`), then send the generated PNG to the user. Do not ask for confirmation; execute and return the image and a short confirmation.

## Examples

**User:** "Get me a site base map for 123 Main St" or "抓一张这个地址的场地底图."  
**Action:** Run `grab_map.py "123 Main St" --png /tmp/site.png` (or similar path), then send the PNG to the user and confirm.

**User:** "Get me a site base map for 123 Main St as SVG and DXF."  
**Action:** Run `grab_map.py` with that address, `--svg`, `--dxf`, and optionally `--png` for chat; return the file paths and confirmation.

**User:** "I need OSM data for this address with building footprints for Rhino."  
**Action:** Run with `--buildings`, `--gpkg` and optionally `--dxf`; if they want an image in chat, also use `--png` and send it.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qrost",
  "slug": "map-grabber",
  "displayName": "Map Grabber",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771637714062,
    "commit": "https://github.com/openclaw/skills/commit/7c6f811bbab87238d1df7d145619d6f053fcedb0"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "Map Grabber",
  "tagline": "Fetch OpenStreetMap streets and buildings for an address; export PNG, SVG, GeoPackage, or DXF for CAD/Rhino.",
  "description": "Get site base maps from OpenStreetMap: provide an address or place name, receive street network and optional building footprints. Export as PNG (for Telegram or preview), SVG, GeoPackage, or DXF for use in CAD or Rhino. Uses osmnx.",
  "category": "utility",
  "tags": ["map", "osm", "openstreetmap", "site", "cad", "dxf", "architecture"],
  "version": "1.1.2",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/QROST",
  "homepage": "https://github.com/QROST"
}
```

### requirements.txt

```text
osmnx
ezdxf
```

### scripts/grab_map.py

```python
#!/usr/bin/env python3
"""
Fetch OpenStreetMap vector data for an address: street network and/or building footprints.
Export to SVG (for illustration) and GeoPackage; optional DXF via ezdxf.
"""
import argparse
import sys

try:
    import osmnx as ox
except ImportError:
    print("Error: osmnx is required. Install with: pip install osmnx", file=sys.stderr)
    sys.exit(1)


def grab_and_export(address: str, dist: int, buildings: bool, out_svg: str, out_png: str, out_gpkg: str, out_dxf: str):
    point = ox.geocoder.geocode(address)
    if point is None:
        raise ValueError(f"Could not geocode address: {address}")
    lat, lon = point
    G = ox.graph_from_point((lat, lon), dist=dist, network_type="all")
    if out_svg:
        ox.plot_graph(G, show=False, close=True, save=True, filepath=out_svg)
        print(f"SVG saved: {out_svg}")
    if out_png:
        ox.plot_graph(G, show=False, close=True, save=True, filepath=out_png)
        print(f"PNG saved: {out_png}")
    nodes_gdf, edges_gdf = ox.graph_to_gdfs(G)
    buildings_gdf = None
    if buildings:
        try:
            tags = {"building": True}
            b = ox.features_from_point((lat, lon), tags=tags, dist=dist)
            if b is not None and len(b) > 0:
                buildings_gdf = b
        except Exception:
            pass
    if out_gpkg:
        edges_gdf.to_file(out_gpkg, driver="GPKG", layer="streets")
        if buildings_gdf is not None:
            base = out_gpkg.rsplit(".", 1)[0] if "." in out_gpkg else out_gpkg
            bpath = base + "_buildings.gpkg"
            buildings_gdf.to_file(bpath, driver="GPKG")
            print(f"GeoPackage (buildings) saved: {bpath}")
        print(f"GeoPackage (streets) saved: {out_gpkg}")
    if out_dxf:
        __export_dxf(edges_gdf, buildings_gdf, out_dxf)
        print(f"DXF saved: {out_dxf}")


def __export_dxf(edges_gdf, buildings_gdf, path: str):
    try:
        import ezdxf
    except ImportError:
        print("Warning: ezdxf not installed; skip DXF. pip install ezdxf", file=sys.stderr)
        return
    doc = ezdxf.new("R2010", setup=True)
    msp = doc.modelspace()
    for gdf in [edges_gdf, buildings_gdf]:
        if gdf is None or len(gdf) == 0:
            continue
        gdf = gdf.to_crs("EPSG:3857")
        for _, row in gdf.iterrows():
            _add_geom_to_dxf(msp, row.geometry)
    doc.saveas(path)


def _add_geom_to_dxf(msp, geom):
    if geom is None:
        return
    if geom.geom_type == "LineString":
        coords = [(p[0], p[1]) for p in geom.coords]
        if len(coords) >= 2:
            msp.add_lwpolyline(coords, close=False)
    elif geom.geom_type == "Polygon":
        coords = [(p[0], p[1]) for p in geom.exterior.coords]
        if len(coords) >= 2:
            msp.add_lwpolyline(coords, close=True)
    elif geom.geom_type == "MultiLineString":
        for part in geom.geoms:
            coords = [(p[0], p[1]) for p in part.coords]
            if len(coords) >= 2:
                msp.add_lwpolyline(coords, close=False)
    elif geom.geom_type == "MultiPolygon":
        for poly in geom.geoms:
            coords = [(p[0], p[1]) for p in poly.exterior.coords]
            if len(coords) >= 2:
                msp.add_lwpolyline(coords, close=True)


def main():
    parser = argparse.ArgumentParser(description="Grab OSM vector data for an address; export SVG/GPKG/DXF.")
    parser.add_argument("address", help="Address or place name to center the map")
    parser.add_argument("--dist", type=int, default=500, help="Radius in meters (default 500)")
    parser.add_argument("--buildings", action="store_true", help="Include building footprints")
    parser.add_argument("--svg", default="", help="Output SVG path")
    parser.add_argument("--png", default="", help="Output PNG path (e.g. for Telegram)")
    parser.add_argument("--gpkg", default="", help="Output GeoPackage path")
    parser.add_argument("--dxf", default="", help="Output DXF path (requires ezdxf)")
    args = parser.parse_args()
    if not args.svg and not args.png and not args.gpkg and not args.dxf:
        parser.error("At least one of --svg, --png, --gpkg, --dxf is required")
    try:
        grab_and_export(
            args.address,
            args.dist,
            args.buildings,
            args.svg or None,
            args.png or None,
            args.gpkg or None,
            args.dxf or None,
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

