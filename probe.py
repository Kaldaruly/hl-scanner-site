import json, urllib.request
def req(url, body):
    r = urllib.request.urlopen(urllib.request.Request("https://www.bitget.com/v1/trigger/trace/" + url, json.dumps({"languageType": 0, **body}).encode(), {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}), timeout=20)
    return json.loads(r.read())["data"]
seen = set()
for rule in range(0, 12):
    try:
        d = req("public/traderView", {"pageNo": 1, "pageSize": 20, "sortRule": rule, "sortFlag": 0, "dataCycle": 90}); r = d["rows"]
        seen |= {x["traderUid"] for x in r}
        print("rule", rule, len(r), len(seen), d.get("maxShowSizes"), [(x["itemVoList"][0]["showColumnCode"], x["itemVoList"][0]["comparedValue"], x["showEquit"], x["totalEquity"]) for x in r[:3]])
    except Exception as e: print("rule", rule, repr(e))
for p in (2, 60, 200, 600):
    try: r = req("public/traderView", {"pageNo": p, "pageSize": 20, "sortRule": 2, "sortFlag": 0})["rows"]; print("page", p, len(r))
    except Exception as e: print("page", p, repr(e))
for x in r[:1] or []: pass
u = req("public/traderView", {"pageNo": 1, "pageSize": 20, "sortRule": 2, "sortFlag": 0})["rows"][1]["traderUid"]
c = req("order/currentList", {"traderUid": u, "pageNo": 1, "pageSize": 50}); print("CUR", len(c["items"]), json.dumps(c["items"][:1])[:1900])
h = req("order/historyList", {"traderUid": u, "pageNo": 1, "pageSize": 20}); print("HIS", json.dumps(h["rows"][:1])[:1500])
d = req("public/traderDetailPageV2", {"traderUid": u}); print("DET", {k: v for k, v in d.items() if not isinstance(v, (dict, list))})
y = req("public/cycleData", {"triggerUserId": u, "cycleTime": 90})
for k in ("pnlRows", "roiRows", "netProfitKlineDTO"): print(k, json.dumps(y[k]["rows"][:2] + y[k]["rows"][-3:]))
