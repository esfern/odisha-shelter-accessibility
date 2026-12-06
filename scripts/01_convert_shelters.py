import re, json
import pandas as pd
import geopandas as gpd

raw = open("data/raw/kendrapara_shelters_raw.js", encoding="utf-8").read()
arr = raw[raw.index("["): raw.rindex("]") + 1]
arr = re.sub(r",\s*\]", "]", arr)          # remove trailing comma
df = pd.DataFrame(json.loads(arr))

df.to_csv("data/interim/kendrapara_shelters.csv", index=False)
gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.lon, df.lat), crs="EPSG:4326")
gdf.to_file("data/interim/shelters.gpkg", layer="kendrapara", driver="GPKG")
print(len(df), "shelters;", df.lat.isna().sum(), "missing coordinates")