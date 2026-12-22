import json, urllib.request, urllib.error
def req(name, url, body, n=700):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}), timeout=20)
        t = r.read().decode(); print(f"### {name} {r.status} len={len(t)} {t[:n]}\n") if n else 0
        return json.loads(t)
    except urllib.error.HTTPError as e: print(f"### {name} HTTP {e.code}")
    except Exception as e: print(f"### {name} ERR {e!r}")
G = "https://www.bitget.com/v1/trigger/trace/"
def shape(o, p="", d=0):
    if isinstance(o, dict) and d < 3:
        for k, v in o.items():
            if isinstance(v, (dict, list)): shape(v, p + "." + k, d + 1)
            else: print("  ", p + "." + k, "=", str(v)[:40])
    elif isinstance(o, list): print("  ", p, "LIST", len(o), json.dumps(o[-2:])[:300])
v = req("view", G + "public/traderView", {"pageNo": 1, "pageSize": 20, "languageType": 0}, 0)["data"]["rows"]
print("VIEWROW"); shape(v[0])
u = v[0]["traderUid"]
for ct in (90,): print("CYCLE"); shape(req("c", G + "public/cycleData", {"triggerUserId": u, "cycleTime": ct, "languageType": 0}, 0)["data"])
for ep in ("order/currentList", "order/historyList", "order/openPositionList", "public/currentList", "public/historyList", "order/currentTrackingList", "public/tradeData"):
    req(ep, G + ep, {"traderUid": u, "triggerUserId": u, "pageNo": 1, "pageSize": 5, "languageType": 0})
