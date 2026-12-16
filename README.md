# DFW Bike Lanes: Arlington, Dallas and Fort Worth

An interactive map of bike lanes, separated lanes, cycleways and shared-use paths in Arlington, Dallas and Fort Worth, Texas, with arrows showing the riding direction on each side of the street. Use the city picker at the top left to switch cities.

**Live maps:**
- Arlington: https://bulldozermoath.github.io/arlington-tx-bikelanes/
- Dallas: https://bulldozermoath.github.io/arlington-tx-bikelanes/?city=dallas
- Fort Worth: https://bulldozermoath.github.io/arlington-tx-bikelanes/?city=fortworth

## Data
Bike infrastructure comes from OpenStreetMap through the Overpass API (`fetch_osm.py`). The map uses OpenMapTiles and OpenFreeMap basemaps. Data was last updated on December 15, 2026:

| City | Mapped segments | Cycleways | Shared-use paths | On-street |
|---|---|---|---|---|
| Arlington | 745 | 357 | 254 | 134 |
| Dallas | 2,740 | 1,491 | 237 | 1,012 |
| Fort Worth | 2,291 | 639 | 680 | 972 |

Counts are OpenStreetMap segments, not miles.

To refresh the data, run one of these and upload the new file:
- `python fetch_osm.py` for Arlington (writes `bikelanes.geojson`)
- `python fetch_osm.py dallas` (writes `bikelanes-dallas.geojson`)
- `python fetch_osm.py fortworth` (writes `bikelanes-fortworth.geojson`)

## Credits
Adapted from [bostonopen/bikelanes](https://github.com/bostonopen/bikelanes) by Philip Durbin, under the Apache License 2.0. Changes: the query covers Arlington (with Pantego and Dalworthington Gardens), Dallas and Fort Worth, Texas; a city picker and per-city map centers were added; the data script retries busy Overpass servers.

Map data © OpenStreetMap contributors.
