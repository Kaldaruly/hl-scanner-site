import json, time, urllib.request, urllib.error
def req(name, url, body=None, n=900):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body is not None else None,
            {"User-Agent": "Mozilla/5.0", "Accept": "application/json", "Content-Type": "application/json"}), timeout=20)
        t = r.read().decode("utf-8", "replace")
        if n: print(f"### {name} {r.status} len={len(t)} {t[:n]}\n")
        return json.loads(t)
    except urllib.error.HTTPError as e: print(f"### {name} HTTP {e.code} {e.read(150)!r}\n")
    except Exception as e: print(f"### {name} ERR {e!r}\n")
B = "https://www.binance.com/bapi/futures/v1/friendly/future/copy-trade/"
q = {"pageNumber": 1, "pageSize": 30, "timeRange": "90D", "dataType": "SHARP_RATIO", "favoriteOnly": False, "hideFull": False, "nickname": "", "order": "DESC", "userAsset": 0, "portfolioType": "ALL", "useAiRecommended": False}
for size in (30, 100): 
    d = req(f"list{size}", B + "home-page/query-list", q | {"pageSize": size}, 0); print("size", size, d and (d["data"]["total"], len(d["data"]["list"])))
L = req("l", B + "home-page/query-list", q, 0)["data"]["list"]; shown = 0
for x in L[:20]:
    d = req("d", f"{B}lead-portfolio/detail?portfolioId={x['leadPortfolioId']}", n=0)["data"]
    print(x["leadPortfolioId"], "roi", x["roi"], "pnl", x["pnl"], "mdd", x["mdd"], "items", len(x["chartItems"]), "margin", d["marginBalance"], "show", d["positionShow"], "start", d["startTime"], x.get("tradFiTag"))
    if d["positionShow"] and shown < 2:
        shown += 1
        p = req("pos", f"{B}lead-data/positions?portfolioId={x['leadPortfolioId']}", n=0)["data"]
        a = [z for z in p if float(z.get("positionAmount") or 0)]
        print("POS", len(p), len(a), json.dumps(a[:1] or p[:1]))
    time.sleep(.4)
G = "https://www.bitget.com/v1/trigger/trace/public/"
u = req("bg", G + "traderList", {"pageNo": 1, "pageSize": 20, "sortRule": 2, "sortFlag": 0, "languageType": 0}, 0)
u = u["data"]["rows"][0]["traderUid"]
for ep, b in (("cycleData", {"triggerUserId": u, "cycleTime": 90}), ("traderDetailPageV2", {"traderUid": u}), ("traderDetailPage", {"traderUid": u}), ("profitList", {"triggerUserId": u}),
              ("currentTrackingList", {"traderUid": u, "pageNo": 1, "pageSize": 5}), ("historyTrackingList", {"traderUid": u, "pageNo": 1, "pageSize": 5}), ("traderView", {"pageNo": 1, "pageSize": 5})):
    req("bitget_" + ep, G + ep, {"languageType": 0, **b}, 700)
