"""Refresh data/videos.json from the CompVT YouTube feed (run by GitHub Actions)."""
import json, datetime, sys, urllib.request, urllib.error
import xml.etree.ElementTree as ET

CHANNEL = "UCWmJpiDR4WdlNim0WPIBb4g"
OUT = "data/videos.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def is_short(video_id, link):
    """A Short's feed link points to /shorts/. Otherwise ask YouTube: /shorts/ID answers 200
    for a Short and redirects to the normal watch page for a long video."""
    if "/shorts/" in (link or ""):
        return True
    try:
        req = urllib.request.Request(f"https://www.youtube.com/shorts/{video_id}", method="HEAD",
                                     headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.build_opener(NoRedirect).open(req, timeout=15).status == 200
    except urllib.error.HTTPError:
        return False
    except Exception:
        return False


import time
xml = None
for attempt in range(6):  # YouTube's feed sometimes answers 503 for a moment: retry with a pause
    try:
        req = urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}",
                                     headers={"User-Agent": "Mozilla/5.0 (site updater)"})
        xml = urllib.request.urlopen(req, timeout=30).read()
        break
    except Exception as e:
        print(f"Feed request failed (try {attempt + 1}):", e)
        time.sleep(10 * (attempt + 1))
if xml is None:
    print("Feed unavailable, keeping previous data")
    sys.exit(0)

videos = []
for e in ET.fromstring(xml).findall("a:entry", NS):
    vid = e.findtext("yt:videoId", namespaces=NS)
    link = (e.find("a:link", NS).get("href") if e.find("a:link", NS) is not None else "")
    videos.append({
        "id": vid,
        "title": e.findtext("a:title", namespaces=NS),
        "published": e.findtext("a:published", namespaces=NS),
        "short": is_short(vid, link),
    })

if not videos:
    print("Feed had no videos, keeping previous data")
    sys.exit(0)

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"channel": CHANNEL, "updated": datetime.datetime.utcnow().isoformat() + "Z", "videos": videos}, f, indent=1, ensure_ascii=False)
print(f"Saved {len(videos)} videos ({sum(v['short'] for v in videos)} Shorts)")
