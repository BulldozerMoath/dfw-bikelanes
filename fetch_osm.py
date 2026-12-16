#!/usr/bin/env python3
"""Fetch bike infrastructure for Arlington, Dallas or Fort Worth (Texas) from OpenStreetMap
(Overpass API) and write a GeoJSON file for the map.

Usage:
    python fetch_osm.py              # Arlington (default) -> bikelanes.geojson
    python fetch_osm.py dallas       # Dallas              -> bikelanes-dallas.geojson
    python fetch_osm.py fortworth    # Fort Worth          -> bikelanes-fortworth.geojson
    python fetch_osm.py all          # all three

Adapted from bostonopen/bikelanes (Apache-2.0).
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

# Public Overpass servers, tried in order; the main one often returns 504 under load.
OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
]

# For each city: bounding box (south, west, north, east), the admin_level 8 boundary names to include,
# and the output file. The bbox keeps out other places with the same names.
CITIES = {
    "arlington": {
        "bbox": "32.58,-97.24,32.83,-97.03",
        "names": "Arlington|Pantego|Dalworthington Gardens",
        "output": "bikelanes.geojson",
    },
    "dallas": {
        "bbox": "32.61,-97.00,33.03,-96.55",
        "names": "Dallas",
        "output": "bikelanes-dallas.geojson",
    },
    "fortworth": {
        "bbox": "32.55,-97.56,33.05,-97.03",
        "names": "Fort Worth",
        "output": "bikelanes-fortworth.geojson",
    },
}

QUERY_TEMPLATE = """
[out:json][timeout:300][bbox:{bbox}];
area["boundary"="administrative"]["admin_level"="8"]["name"~"^({names})$"]->.towns;
(
  way["highway"="cycleway"](area.towns);
  way["highway"~"^(path|footway|pedestrian|track)$"]["bicycle"="designated"](area.towns);
  way[~"^cycleway(:both|:left|:right)?$"~"^(lane|track|shared_lane|share_busway|opposite_lane|opposite_track|opposite_share_busway)$"](area.towns);
);
out geom;
"""

SIDE_TYPES = {
    "lane": "lane", "opposite_lane": "lane",
    "track": "track", "opposite_track": "track",
    "shared_lane": "shared", "share_busway": "shared", "opposite_share_busway": "shared",
}
CYCLEWAY_TAGS = ("cycleway", "cycleway:both", "cycleway:left", "cycleway:right")
# Tags the map needs to work out which way each lane runs (e.g. contraflow lanes on one-way streets).
DIRECTION_TAGS = ("oneway", "oneway:bicycle", "cycleway:both:oneway", "cycleway:left:oneway", "cycleway:right:oneway")


def side(tags, which):
    """Bike facility on one side of a road: cycleway:<side>, else cycleway:both, else cycleway."""
    for key in (f"cycleway:{which}", "cycleway:both", "cycleway"):
        if key in tags:
            return SIDE_TYPES.get(tags[key])
    return None


def overpass(query, rounds=3, wait=30):
    """Try each server; skip errors and empty or non-JSON replies; retry a few rounds."""
    data = urllib.parse.urlencode({"data": query}).encode()
    for attempt in range(rounds):
        for url in OVERPASS_URLS:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "arlington-tx-bikelanes"})
            try:
                with urllib.request.urlopen(req, timeout=400) as resp:
                    elements = json.load(resp)["elements"]
            except Exception as e:  # HTTP errors, timeouts, and error pages that are not JSON
                print(f"{url} failed: {e}", file=sys.stderr)
                continue
            if elements:
                print(f"OK from {url}: {len(elements)} elements")
                return elements
            print(f"{url} returned no data", file=sys.stderr)
        if attempt < rounds - 1:
            print(f"All servers failed; waiting {wait} s before retrying...", file=sys.stderr)
            time.sleep(wait)
    sys.exit("All Overpass servers failed - try again in a few minutes")


def fetch_city(key):
    city = CITIES[key]
    elements = overpass(QUERY_TEMPLATE.format(bbox=city["bbox"], names=city["names"]))

    features = []
    for el in elements:
        if el["type"] != "way" or "geometry" not in el:
            continue
        tags = el.get("tags", {})
        if tags.get("highway") == "cycleway":
            kind = "cycleway"
        elif tags.get("highway") in ("path", "footway", "pedestrian", "track"):
            kind = "path"
        else:
            kind = "road"
        features.append({
            "type": "Feature",
            "properties": {
                "id": el["id"],
                "kind": kind,
                "left": side(tags, "left") if kind == "road" else None,
                "right": side(tags, "right") if kind == "road" else None,
                "name": tags.get("name"),
                "tags": {k: tags[k] for k in ("highway", *CYCLEWAY_TAGS, *DIRECTION_TAGS) if k in tags},
            },
            "geometry": {
                "type": "LineString",
                "coordinates": [[round(p["lon"], 6), round(p["lat"], 6)] for p in el["geometry"]],
            },
        })

    with open(city["output"], "w") as f:
        json.dump({"type": "FeatureCollection", "features": features}, f, separators=(",", ":"))
    print(f"Wrote {len(features)} features to {city['output']}")
    return city["output"]


def main(arg="arlington"):
    keys = list(CITIES) if arg == "all" else [arg]
    for key in keys:
        if key not in CITIES:
            sys.exit(f"Unknown city '{key}'. Use one of: {', '.join(CITIES)}, all")
        fetch_city(key)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "arlington")
