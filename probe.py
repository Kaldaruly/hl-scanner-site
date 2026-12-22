"""Проверка публичных страниц копитрейдинга: Binance, Bybit, Bitget."""
import json, urllib.parse, urllib.request, urllib.error
def req(name, url, body=None, n=900):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body is not None else None,
            {"User-Agent": "Mozilla/5.0", "Accept": "application/json", "Content-Type": "application/json"}), timeout=20)
        t = r.read().decode("utf-8", "replace"); print(f"### {name} {r.status} len={len(t)} {t[:n]}\n"); return json.loads(t)
    except urllib.error.HTTPError as e: print(f"### {name} HTTP {e.code} {e.read(200)!r}\n")
    except Exception as e: print(f"### {name} ERR {e!r}\n")
B = "https://www.binance.com/bapi/futures/v1/"
L = req("binance_list", B + "friendly/future/copy-trade/home-page/query-list", {"pageNumber": 1, "pageSize": 5, "timeRange": "90D", "dataType": "PNL", "favoriteOnly": False, "hideFull": False, "nickname": "", "order": "DESC", "userAsset": 0, "portfolioType": "PUBLIC", "useAiRecommended": False}, 1800)
try:
    p = L["data"]["list"][0]["leadPortfolioId"]
    for dt in ("ROI", "PNL"): req("binance_chart_" + dt, f"{B}public/future/copy-trade/lead-portfolio/chart-data?dataType={dt}&portfolioId={p}&timeRange=90D", n=500)
    req("binance_detail", f"{B}friendly/future/copy-trade/lead-portfolio/detail?portfolioId={p}", n=1500)
    req("binance_pos", f"{B}friendly/future/copy-trade/lead-data/positions?portfolioId={p}", n=1200)
    req("binance_hist", B + "friendly/future/copy-trade/lead-portfolio/position-history", {"pageNumber": 1, "pageSize": 2, "portfolioId": p, "sort": "OPENING"}, 1200)
except Exception as e: print("binance chain", repr(e))
Y = "https://api2.bybit.com/fapi/beehive/public/v1/common/"
L = req("bybit_list", Y + "dynamic-leader-list?pageNo=1&pageSize=5&dataDuration=DATA_DURATION_NINETY_DAY&sortField=LEADER_SORT_FIELD_SORT_ROI&sortType=SORT_TYPE_DESC", n=1800)
try:
    m = urllib.parse.quote(L["result"]["leaderDetails"][0]["leaderMark"], safe="")
    req("bybit_income", f"{Y}leader-income?leaderMark={m}", n=1500)
    req("bybit_yield", f"{Y}yield-trend?dayCycleType=DAY_CYCLE_TYPE_NINETY_DAY&leaderMark={m}", n=900)
    req("bybit_pos", f"{Y}order/list-detail?leaderMark={m}&pageSize=5&page=1", n=1200)
    req("bybit_hist", f"{Y}leader-history?leaderMark={m}&pageSize=2&page=1", n=1200)
except Exception as e: print("bybit chain", repr(e))
req("bybit_api", "https://api.bybit.com/v5/market/time")
req("bitget_list", "https://www.bitget.com/v1/trigger/trace/public/traderList", {"pageNo": 1, "pageSize": 5, "sortRule": 0, "sortFlag": 0, "languageType": 0}, 1500)
req("bitget_time", "https://api.bitget.com/api/v2/public/time")
req("bitget_cp", "https://api.bitget.com/api/v2/copy/mix-broker/query-traders?pageNo=1")
