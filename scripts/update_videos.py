"""Refresh data/videos.json from the CompVT YouTube feed (run by GitHub Actions)."""
import json, datetime, sys, urllib.request
import xml.etree.ElementTree as ET

CHANNEL = "UCWmJpiDR4WdlNim0WPIBb4g"
OUT = "data/videos.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

try:
    xml = urllib.request.urlopen(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}", timeout=30).read()
except Exception as e:
    print("Feed request failed, keeping previous data:", e)
    sys.exit(0)

videos = [{
    "id": e.findtext("yt:videoId", namespaces=NS),
    "title": e.findtext("a:title", namespaces=NS),
    "published": e.findtext("a:published", namespaces=NS),
} for e in ET.fromstring(xml).findall("a:entry", NS)]

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"channel": CHANNEL, "updated": datetime.datetime.utcnow().isoformat() + "Z", "videos": videos}, f, indent=1, ensure_ascii=False)
print(f"Saved {len(videos)} videos")
