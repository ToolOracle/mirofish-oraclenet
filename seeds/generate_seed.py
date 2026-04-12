#!/usr/bin/env python3
"""
MiroFish x OracleNet — Seed Generator

Generates real-time, evidence-grade seed data for MiroFish simulations
using FeedOracle's OracleNet (102 MCP servers, 860+ tools).

Usage:
    python generate_seed.py --scenario usdt_mica_ban
    python generate_seed.py --scenario fed_emergency_cut --output seeds/
    python generate_seed.py --list

No API key needed (free tier: 100 calls/day).
"""
import argparse, json, sys, os
from datetime import datetime, timezone
try:
    import httpx
except ImportError:
    print("pip install httpx"); sys.exit(1)

BASE = "https://feedoracle.io"
TOOLORACLE = "https://tooloracle.io"

SCENARIOS = {
    "usdt_mica_ban": {
        "title": "USDT banned under MiCA Art. 45",
        "description": "Simulate USDT blocked for EU trading. Market cascade, volume shift, DeFi exposure.",
        "oracles": [
            {"name": "usdt_mica", "url": f"{BASE}/mcp/", "tool": "mica_status", "args": {"token": "USDT"}},
            {"name": "usdt_peg", "url": f"{BASE}/mcp/", "tool": "peg_deviation", "args": {"token": "USDT"}},
            {"name": "usdc_mica", "url": f"{BASE}/mcp/", "tool": "mica_status", "args": {"token": "USDC"}},
            {"name": "risk_usdt", "url": f"{BASE}/mcp/risk/sse", "tool": "risk_assessment", "args": {"token": "USDT"}},
            {"name": "risk_usdc", "url": f"{BASE}/mcp/risk/sse", "tool": "risk_assessment", "args": {"token": "USDC"}},
            {"name": "macro", "url": f"{BASE}/mcp/macro/sse", "tool": "macro_regime", "args": {}},
            {"name": "stress", "url": f"{BASE}/mcp/macro/sse", "tool": "market_stress", "args": {}},
            {"name": "btc", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_price", "args": {}},
        ],
    },
    "fed_emergency_cut": {
        "title": "Emergency Fed rate cut — DeFi yield explosion",
        "description": "Simulate emergency 100bp cut. DeFi yields, stablecoin demand, safe haven flows.",
        "oracles": [
            {"name": "fed", "url": f"{BASE}/mcp/macro/sse", "tool": "fed_watch", "args": {}},
            {"name": "yield", "url": f"{BASE}/mcp/macro/sse", "tool": "yield_curve", "args": {}},
            {"name": "recession", "url": f"{BASE}/mcp/macro/sse", "tool": "recession_risk", "args": {}},
            {"name": "defi", "url": f"{BASE}/mcp/macro/sse", "tool": "defi_rates", "args": {}},
            {"name": "haven", "url": f"{BASE}/mcp/macro/sse", "tool": "safe_haven_flows", "args": {}},
            {"name": "macro", "url": f"{BASE}/mcp/macro/sse", "tool": "macro_regime", "args": {}},
            {"name": "btc", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_price", "args": {}},
        ],
    },
    "stablecoin_depeg": {
        "title": "Major stablecoin loses peg — contagion",
        "description": "UST-style depeg. Protocol collapse, cross-stablecoin contagion, fund flows.",
        "oracles": [
            {"name": "peg_usdt", "url": f"{BASE}/mcp/", "tool": "peg_history", "args": {"token": "USDT"}},
            {"name": "peg_usdc", "url": f"{BASE}/mcp/", "tool": "peg_history", "args": {"token": "USDC"}},
            {"name": "peg_dai", "url": f"{BASE}/mcp/", "tool": "peg_history", "args": {"token": "DAI"}},
            {"name": "risk_usdt", "url": f"{BASE}/mcp/risk/sse", "tool": "risk_assessment", "args": {"token": "USDT"}},
            {"name": "liquidity", "url": f"{BASE}/mcp/", "tool": "market_liquidity", "args": {"token": "USDT"}},
            {"name": "macro", "url": f"{BASE}/mcp/macro/sse", "tool": "macro_regime", "args": {}},
            {"name": "stress", "url": f"{BASE}/mcp/macro/sse", "tool": "market_stress", "args": {}},
        ],
    },
    "btc_halving_impact": {
        "title": "Post-halving supply shock — miner economics",
        "description": "BTC halving: miners, hashrate, fees, price impact, macro context.",
        "oracles": [
            {"name": "btc_price", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_price", "args": {}},
            {"name": "halving", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_halving", "args": {}},
            {"name": "stats", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_stats", "args": {}},
            {"name": "fees", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_fees", "args": {}},
            {"name": "mempool", "url": f"{TOOLORACLE}/btc/mcp/", "tool": "btc_mempool", "args": {}},
            {"name": "macro", "url": f"{BASE}/mcp/macro/sse", "tool": "macro_regime", "args": {}},
        ],
    },
    "rwa_tokenization_boom": {
        "title": "EU RWA market opens — institutional inflows",
        "description": "EU green light for tokenized RWA. Compliance readiness, ETH gas, macro regime.",
        "oracles": [
            {"name": "leaderboard", "url": f"{BASE}/mcp/", "tool": "evidence_leaderboard", "args": {}},
            {"name": "mica_market", "url": f"{BASE}/mcp/", "tool": "mica_market_overview", "args": {}},
            {"name": "usdc_check", "url": f"{BASE}/mcp/", "tool": "compliance_preflight", "args": {"token": "USDC"}},
            {"name": "macro", "url": f"{BASE}/mcp/macro/sse", "tool": "macro_regime", "args": {}},
        ],
    },
}

def call_oracle(url, tool, args):
    try:
        with httpx.Client(timeout=30) as c:
            r = c.post(url, json={"jsonrpc":"2.0","method":"tools/call","params":{"name":tool,"arguments":args},"id":1}, headers={"Content-Type":"application/json"})
            return {"status":"ok","data":r.json(),"tool":tool} if r.status_code==200 else {"status":"error","code":r.status_code,"tool":tool}
    except Exception as e:
        return {"status":"error","message":str(e),"tool":tool}

def generate_seed(name, output_dir="."):
    if name not in SCENARIOS: print(f"Unknown: {name}\nAvailable: {', '.join(SCENARIOS.keys())}"); sys.exit(1)
    s = SCENARIOS[name]
    print(f"Generating: {s['title']}\nCalling {len(s['oracles'])} oracles...")
    seed = {"meta":{"generator":"FeedOracle OracleNet v2.0","scenario":name,"title":s["title"],"timestamp":datetime.now(timezone.utc).isoformat(),"source":"https://feedoracle.io"},"data":{}}
    for i, o in enumerate(s["oracles"], 1):
        print(f"  [{i}/{len(s['oracles'])}] {o['name']}...", end=" ")
        seed["data"][o["name"]] = call_oracle(o["url"], o["tool"], o["args"])
        print("ok" if seed["data"][o["name"]]["status"]=="ok" else "error")
    os.makedirs(output_dir, exist_ok=True)
    fn = f"{output_dir}/seed_{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(fn,"w") as f: json.dump(seed, f, indent=2, default=str)
    print(f"\nSeed: {fn}\nMiroFish: cp {fn} input/source_files/")
    return fn

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="MiroFish seed generator")
    p.add_argument("--scenario","-s"); p.add_argument("--output","-o",default="."); p.add_argument("--list","-l",action="store_true")
    a = p.parse_args()
    if a.list:
        for n,s in SCENARIOS.items(): print(f"  {n}: {s['title']} ({len(s['oracles'])} oracles)")
    elif a.scenario: generate_seed(a.scenario, a.output)
    else: p.print_help()
