# Arlington, TX Bike Lanes

An interactive map of bike lanes, separated lanes, cycleways and shared-use paths in Arlington, Texas, with arrows showing the riding direction on each side of the street.

**Live map:** https://bulldozermoath.github.io/arlington-tx-bikelanes/

## Data
Bike infrastructure comes from OpenStreetMap through the Overpass API (`fetch_osm.py`). The map uses OpenMapTiles and OpenFreeMap basemaps. The data was last updated on December 15, 2026, with 745 features.

To refresh the data, run `python fetch_osm.py` and upload the new `bikelanes.geojson`.

## Credits
Adapted from [bostonopen/bikelanes](https://github.com/bostonopen/bikelanes) by Philip Durbin, under the Apache License 2.0. Changes: the query area was set to Arlington, Pantego and Dalworthington Gardens, Texas, and the map center, zoom and title were updated.

Map data © OpenStreetMap contributors.
