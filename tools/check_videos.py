#!/usr/bin/env python3
"""Compare tools/videos.json with what a signed-out visitor sees on the YouTube channel.

The channel's Videos, Shorts and Live tabs list public videos only, so an unlisted or
private video never shows up here. Prints what is listed on the site but not public,
and what is public but not on the site. Exit code 1 if the site lists a video that is
not public.
"""
import json, re, sys, urllib.request
from pathlib import Path

CHANNEL = "https://www.youtube.com/@qasasibnkathir"
HEAD = {"Accept-Language": "en", "User-Agent": "Mozilla/5.0"}


def get(url, body=None):
    head = dict(HEAD)
    if body is not None:
        head["Content-Type"] = "application/json"
        body = json.dumps(body).encode()
    return urllib.request.urlopen(urllib.request.Request(url, body, head), timeout=60).read().decode()


def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def items(data):
    """Video ids and the next page's token, from one page of a channel tab."""
    ids, token = [], None
    for n in walk(data):
        for key in ("richItemRenderer", "gridVideoRenderer"):
            if key in n:
                m = re.search(r'"(?:videoId|contentId)": "([\w-]{11})"', json.dumps(n[key]))
                if m:
                    ids.append(m.group(1))
        if "continuationItemRenderer" in n:
            for c in walk(n["continuationItemRenderer"]):
                if "continuationCommand" in c:
                    token = c["continuationCommand"]["token"]
    return ids, token


def tab(name):
    html = get(f"{CHANNEL}/{name}")
    data = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S).group(1))
    # A tab the channel does not have falls back to its home page.
    selected = [t["tabRenderer"] for t in walk(data) if "tabRenderer" in t and t["tabRenderer"].get("selected")]
    url = selected[0]["endpoint"]["commandMetadata"]["webCommandMetadata"]["url"] if selected else ""
    if not url.endswith("/" + name):
        return []
    version = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html).group(1)
    ids, token = items(selected[0])
    while token:
        page = json.loads(get("https://www.youtube.com/youtubei/v1/browse?prettyPrint=false", {
            "context": {"client": {"clientName": "WEB", "clientVersion": version, "hl": "en"}},
            "continuation": token}))
        more, token = items(page)
        if not more:
            break
        ids += more
    return list(dict.fromkeys(ids))


def main():
    data = json.loads((Path(__file__).parent / "videos.json").read_text(encoding="utf-8"))
    listed = {v["id"] for v in data["films"] + data.get("retold", []) + data["shorts"]}
    left_out = data["left_out"]
    public = {}
    for name in ("videos", "shorts", "streams"):
        found = tab(name)
        print(f"{name}: {len(found)} public")
        public.update(dict.fromkeys(found, name))
    gone = sorted(listed - public.keys())
    new = sorted(public.keys() - listed - left_out.keys())
    print("on the site but NOT public:", gone or "none")
    print("public but not on the site:", [f"{public[i]}/{i}" for i in new] or "none")
    print("left out on purpose:", len(left_out))
    return 1 if gone else 0


if __name__ == "__main__":
    sys.exit(main())
