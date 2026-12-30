"""Fetch Instagram posts (and media) for tbt_rescue / tbt_adopt via the Graph API.

Writes everything under ./raw :
  raw/<account>/posts.json        list of posts since SINCE (newest first)
  raw/<account>/<id>/N.jpg        images (carousel children included)
  raw/<account>/<id>/frames/*.jpg video frames, 2 per second, 540px wide
  raw/summary.json                counts, incl. videos the API returned no file for
Tokens come from env vars and are never printed.
"""
import json, os, subprocess, sys, urllib.request, urllib.parse

ACCOUNTS = {
    "tbt_rescue": ("17841450606990691", "IG_TOKEN_RESCUE"),
    "tbt_adopt": ("17841456297687342", "IG_TOKEN_ADOPT"),
}
CFG = json.load(open("scripts/fetch_config.json")) if os.path.exists("scripts/fetch_config.json") else {}
SINCE = CFG.get("since") or os.environ.get("SINCE", "2026-12-01")
UNTIL = CFG.get("until")          # exclusive, YYYY-MM-DD; None = up to now
MEDIA = CFG.get("media", "all")   # "all" | "none" (captions only) | list of shortcodes to download
FPS = CFG.get("fps", 2)
FIELDS = ("id,caption,media_type,media_product_type,media_url,thumbnail_url,permalink,timestamp,"
          "children{id,media_type,media_url,thumbnail_url}")


def get(url, params, token):
    q = dict(params, access_token=token)
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(q), timeout=60) as r:
        return json.load(r)


def download(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())


summary = {"since": SINCE, "until": UNTIL, "media": MEDIA if isinstance(MEDIA, str) else len(MEDIA), "accounts": {}}
for name, (ig_id, env) in ACCOUNTS.items():
    token = os.environ.get(env)
    info = {"posts": 0, "videos": 0, "videos_without_file": [], "error": None}
    summary["accounts"][name] = info
    if not token:
        info["error"] = f"{env} is not set"
        continue
    posts, url, params = [], f"https://graph.facebook.com/{ig_id}/media", {"fields": FIELDS, "limit": 50}
    try:
        while url:
            data = get(url, params, token)
            stop = False
            for p in data.get("data", []):
                if p["timestamp"][:10] < SINCE:
                    stop = True
                    break
                if UNTIL and p["timestamp"][:10] >= UNTIL:
                    continue
                posts.append(p)
            nxt = data.get("paging", {}).get("next")
            if stop or not nxt:
                break
            url, params = nxt.split("?")[0], dict(urllib.parse.parse_qsl(nxt.split("?")[1]))
            params.pop("access_token", None)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        info["error"] = f"HTTP {e.code}: {body[:400]}"
        continue

    base = f"raw/{name}"
    os.makedirs(base, exist_ok=True)
    for p in posts:
        pid, d = p["id"], f"{base}/{p['id']}"
        code = p["permalink"].rstrip("/").split("/")[-1]
        if MEDIA == "none" or (isinstance(MEDIA, list) and code not in MEDIA):
            for c in p.get("children", {}).get("data", []):
                c.pop("media_url", None); c.pop("thumbnail_url", None)
            p.pop("media_url", None); p.pop("thumbnail_url", None)
            continue
        items = [c for c in p.get("children", {}).get("data", [])] or [p]
        n = 0
        for c in items:
            if c["media_type"] == "VIDEO":
                info["videos"] += 1
                if not c.get("media_url"):
                    info["videos_without_file"].append(p["permalink"])
                    if c.get("thumbnail_url"):
                        n += 1; download(c["thumbnail_url"], f"{d}/{n}.jpg")
                    continue
                vid = f"/tmp/{c['id']}.mp4"
                download(c["media_url"], vid)
                os.makedirs(f"{d}/frames", exist_ok=True)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-i", vid, "-vf", f"fps={FPS},scale=540:-2",
                                "-q:v", "4", f"{d}/frames/{c['id']}_%03d.jpg"], check=True)
                if c.get("thumbnail_url"):
                    n += 1; download(c["thumbnail_url"], f"{d}/{n}.jpg")
            elif c.get("media_url"):
                n += 1; download(c["media_url"], f"{d}/{n}.jpg")
        for c in items:   # media URLs expire, keep only stable fields
            c.pop("media_url", None); c.pop("thumbnail_url", None)
        p.pop("media_url", None); p.pop("thumbnail_url", None)
    json.dump(posts, open(f"{base}/posts.json", "w"), ensure_ascii=False, indent=1)
    info["posts"] = len(posts)

json.dump(summary, open("raw/summary.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))
