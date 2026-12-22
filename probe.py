"""Какие биржи отдают публичные данные трейдеров с этого сервера (без ключей)."""
import json, urllib.request, urllib.error

def req(name, url, body=None, headers=None):
    h = {"User-Agent": "Mozilla/5.0", "Accept": "application/json", "Content-Type": "application/json", **(headers or {})}
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body is not None else None, h), timeout=20)
        t = r.read(400_000).decode("utf-8", "replace")
        print(f"### {name} {r.status} len={len(t)} {t[:700]!r}\n")
        return t
    except urllib.error.HTTPError as e:
        print(f"### {name} HTTP {e.code} {e.read(200)!r}\n")
    except Exception as e:
        print(f"### {name} ERR {e!r}\n")

O = "https://www.okx.com/api/v5/copytrading/"
t = req("okx_rank", O + "public-lead-traders?instType=SWAP&sortType=pnl_ratio&limit=2")
try:
    code = json.loads(t)["data"][0]["ranks"][0]["uniqueCode"]
    for ep, q in (("public-stats", "&lastDays=3"), ("public-pnl", "&lastDays=3"), ("public-weekly-pnl", ""),
                  ("public-current-subpositions", "&limit=2"), ("public-subpositions-history", "&limit=2")):
        req("okx_" + ep, f"{O}{ep}?instType=SWAP&uniqueCode={code}{q}")
except Exception as e:
    print("okx chain", repr(e))
req("dydx_height", "https://indexer.dydx.trade/v4/height")
req("aster_time", "https://fapi.asterdex.com/fapi/v1/time")
req("pacifica_lb", "https://api.pacifica.fi/api/v1/leaderboard")
req("drift_lb", "https://data.api.drift.trade/stats/leaderboard?limit=2")
req("gmx_accounts", "https://gmx.squids.live/gmx-synthetics-arbitrum:prod/api/graphql",
    {"query": "{accountStats(limit:2,orderBy:realizedPnl_DESC){id realizedPnl wins losses volume}}"})
req("ostium", "https://metadata-backend.ostium.io/PricePublish/latest-prices")
req("hl_vaults", "https://stats-data.hyperliquid.xyz/Mainnet/vaults")
