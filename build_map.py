import json
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlencode
from urllib.request import urlopen

from shapely import get_parts, total_bounds
from shapely.geometry import box, shape
from shapely.ops import polylabel

LA = "https://maps.lacity.org/lahub/rest/services/Boundaries/MapServer"
COUNTY = "https://dpw.gis.lacounty.gov/dpw/rest/services/CityBoundaries/MapServer"


def download(layer, fields, where="1=1", **params):
    query = urlencode({
        "f": "geojson", "outSR": 4326, "outFields": fields, "where": where,
        "maxAllowableOffset": 0.00035, "geometryPrecision": 5, **params,
    })
    with urlopen(f"{layer}/query?{query}", timeout=45) as response:
        data = json.load(response)
    if not data.get("features") or data.get("exceededTransferLimit"):
        raise ValueError(f"Could not download the full layer: {layer}")
    return data


def label_point(geometry):
    polygon = max((p for p in get_parts(geometry) if p.geom_type == "Polygon"), key=lambda p: p.area)
    return polylabel(polygon, tolerance=0.001)


def main():
    districts = download(f"{LA}/13", "District")
    councils = download(f"{LA}/18", "NAME")
    council_shapes = {
        f["properties"]["NAME"]: shape(f["geometry"]).buffer(0)
        for f in councils["features"]
    }

    district_shapes = [shape(f["geometry"]).buffer(0) for f in districts["features"]]
    points = []
    for feature, district in zip(districts["features"], district_shapes):
        name = max(council_shapes, key=lambda name: district.intersection(council_shapes[name]).area)
        point = label_point(district)
        feature["properties"].update(
            label=name.removesuffix(" NC").removesuffix(" NDC").title(),
            label_at=[point.x, point.y],
        )
        points.append(point)

    west, south, east, north = total_bounds(district_shapes)
    padding = (north - south) / 8
    view = box(west - padding, south - padding, east + padding, north + padding)
    cities = download(
        f"{COUNTY}/1", "CITY_NAME", where="FEAT_TYPE='Land'",
        geometry=",".join(map(str, view.bounds)), geometryType="esriGeometryEnvelope", inSR=4326,
    )
    cities["view_bounds"] = view.bounds

    # Label the bigger nearby cities first and leave room between names.
    candidates = {}
    for feature in cities["features"]:
        name = feature["properties"]["CITY_NAME"]
        if name in ("Los Angeles", "Unincorporated"):
            continue
        area = shape(feature["geometry"]).buffer(0).intersection(view)
        if area.area and (name not in candidates or area.area > candidates[name][0].area):
            candidates[name] = (area, feature)

    for area, feature in sorted(candidates.values(), key=lambda item: item[0].area, reverse=True):
        point = label_point(area)
        if all(point.distance(other) >= padding for other in points):
            feature["properties"]["label_at"] = [point.x, point.y]
            points.append(point)

    target = Path(__file__).resolve().parent / "data/reference"
    target.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target) as temp:
        for name, data in [("la_council_districts", districts), ("la_area_cities", cities)]:
            path = Path(temp) / f"{name}.geojson"
            path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8")
        for path in Path(temp).iterdir():
            path.replace(target / path.name)


if __name__ == "__main__":
    main()
