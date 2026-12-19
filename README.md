# DFW Bike Lanes: Arlington, Dallas and Fort Worth

An interactive map of bike lanes, separated lanes, cycleways and shared-use paths in Arlington, Dallas and Fort Worth, Texas, with arrows showing the riding direction on each side of the street.

**Live maps:**
- Arlington: https://bulldozermoath.github.io/dfw-bikelanes/
- Dallas: https://bulldozermoath.github.io/dfw-bikelanes/?city=dallas
- Fort Worth: https://bulldozermoath.github.io/dfw-bikelanes/?city=fortworth

## What's on the map
- **Summary card (top left):** total km of bike facilities, km of protected or separated lanes, and the share of the network that is shared lanes only. The numbers are calculated in the browser from the loaded GeoJSON and update when the city changes.
- **Story tabs (bottom left):** each city has tabs that fly the map to a place, with a short caption. Arlington: Overview, UTA Campus, Downtown Arlington, Entertainment District, Gaps in the network. Dallas: Overview, Downtown, Katy Trail, Deep Ellum, Gaps in the network. Fort Worth: Overview, Downtown, Trinity Trails, Near Southside, Gaps in the network.
- **Basemap switcher (bottom right):** Night, Light and Satellite. The bike lanes stay on top when the basemap changes.
- **Layers panel (top right):** a switch for each facility type and a city dropdown. The dropdown updates the `?city=` part of the address without reloading the page, so old links still work.
- **How this map was made:** a panel that explains the data, the method and the credits.

## How the numbers are worked out
- Lengths are calculated from the line geometry with Turf.js.
- On streets, each side with a bike facility is counted on its own, so a street with a lane on both sides counts twice. Cycleways and paths count once.
- Protected or separated means `cycleway=track` or `highway=cycleway`. Shared-use paths are in the total but are not counted as protected.
- Shared lanes means sharrows (`cycleway=shared_lane`) and shared bus lanes. The percentage is out of all facilities, including ones hidden in the layers panel.

## Editing the story tabs
Open `index.html` and find the `STORIES` object near the top of the script. Each tab has a name, center, zoom, pitch, bearing and caption. Change the values and commit.

## Data
Bike infrastructure comes from OpenStreetMap through the Overpass API (`fetch_osm.py`). Data was last updated on December 15, 2026:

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

OpenStreetMap data may be incomplete or out of date. If something is missing or wrong, anyone can correct it directly on [OpenStreetMap](https://www.openstreetmap.org).

## How it is built
- One `index.html` file with the HTML, CSS and JavaScript together. No server, no build step and no API keys.
- [MapLibre GL JS](https://maplibre.org) draws the map and [Turf.js](https://turfjs.org) measures the lengths. Both load from a CDN.
- Hosted free on GitHub Pages.
- Basemaps: OpenFreeMap (Light), CARTO dark-matter (Night) and Esri World Imagery (Satellite).

## Credits
Adapted from [bostonopen/bikelanes](https://github.com/bostonopen/bikelanes) by Philip Durbin, under the Apache License 2.0. Changes: the query covers Arlington (with Pantego and Dalworthington Gardens), Dallas and Fort Worth, Texas; a city picker, per-city map centers, a summary card, story tabs, a basemap switcher and a layers panel were added; the data script retries busy Overpass servers.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL). Basemaps © OpenFreeMap and OpenMapTiles, © CARTO, and imagery © Esri, Maxar, Earthstar Geographics and the GIS User Community.

Made by Moath Alshannaq, PhD student, Civil Engineering, UTA.
[GitHub](https://github.com/BulldozerMoath) · [LinkedIn](https://www.linkedin.com/in/moath-alshannaq)
