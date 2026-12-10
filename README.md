<!-- mcp-name: io.feedoracle/mirofish-oraclenet -->
# 🐟 MiroFish × OracleNet — 860+ Real-Time Oracle Tools for Swarm Predictions

> **Status (2026-12-10):** many ToolOracle MCP route prefixes are on hold (class per tool: https://tooloracle.io/.well-known/x402.json). The Business & Travel servers listed below (jobs, flights, hotels, shopping, news, e-commerce, maps, ranking, leads, HR, insurance, invoices, legal) are on hold and answer `tool_unavailable`; AgentGuard is retired. The macro SSE URL is replaced by the streamable endpoint `https://feedoracle.io/mcp/macro/`. Current classes per tool: https://tooloracle.io/.well-known/x402.json

> **OracleNet mesh routing · Claude Managed Agents compatible**

[![Oracles](https://img.shields.io/badge/OracleNet-102_servers-3B82F6?style=flat-square)](https://tooloracle.io/oraclenet/cockpit.json)
[![Tools](https://img.shields.io/badge/MCP_Tools-860+-10B898?style=flat-square)](https://tooloracle.io/assets/catalog.json)
[![Soak Test](https://img.shields.io/badge/soak_test-12%2F12-10B898?style=flat-square)](https://tooloracle.io/oraclenet/soak.json)
[![Chiark Score](https://img.shields.io/badge/Chiark-95%2F100-3B82F6?style=flat-square)](https://chiark.ai)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-v3.0.0-10B898?style=flat-square)](https://registry.modelcontextprotocol.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## What changed since v1

| | v1 (March 2026) | v2 — OracleNet (April 2026) |
|---|---|---|
| **Servers** | 44 | **102** |
| **Tools** | 484 | **860+** |
| **Architecture** | Static server list | **OracleNet mesh** with neural routing |
| **Routing** | Manual endpoint selection | **`quantum_ask`** — one call, auto-routed |
| **Chains** | 6 blockchains | **13 blockchains** + payments |
| **Agent governance** | None | **AgentGuard** — audit, KYA, policy |
| **Managed Agents** | Not available | **Claude Managed Agents** integration |
| **On-chain proof** | Evidence packs only | **Base Mainnet escrow** (historical record, not re-verified 2026-12-10) |
| **Quality score** | Untested | **Chiark.ai 95/100** |

---

## The idea

[MiroFish](https://github.com/666ghj/MiroFish) simulations are only as good as their seed data. Most users paste news articles — unstructured, unverified, stale.

**OracleNet gives your 10,000 simulated agents access to:**

| Data Category | Servers | Tools | Examples |
|---|---|---|---|
| **Compliance** | 5 | 79 | MiCA status, DORA evidence, peg deviation, reserves |
| **Blockchain** | 13 | 117 | ETH, SOL, BTC, ARB, BASE, SUI, TON, HBAR, APT, BNB, XLM, XRPL, Flare |
| **Finance** | 8 | 72 | Macro regime, Fed watch, yield curve, payments, invoicing |
| **Business** | 12 | 96 | Jobs, flights, hotels, shopping, news, e-commerce |
| **Intelligence** | 6 | 48 | SEO, leads, events, maps, insurance, legal |
| **Infrastructure** | 4 | 34 | AgentGuard, health monitoring, OracleNet routing |

Tool-call receipts are ES256K-signed; they do not currently bind the returned output.

---

## Quick start

### Option 1: One-call routing (recommended)

```python
import httpx

# Note (2026-12-10): this HTTP route answers 404 and quantum_ask is on hold (tool_unavailable)
# quantum_ask routes your question to the best oracle automatically
response = httpx.post("https://feedoracle.io/oraclenet/quantum_ask", json={
    "question": "What is the MiCA compliance status of USDT?",
    "context": "mirofish_seed"
})

seed_data = response.json()
# → Routed to compliance oracle, signed evidence returned
```

### Option 2: Direct MCP connection

```bash
# Connect any MCP client
claude mcp add --transport http feedoracle https://feedoracle.io/mcp/
```

### Option 3: Claude Managed Agents

```bash
# Full autonomous agent with 5 MCP servers
export ANTHROPIC_API_KEY="sk-ant-..."
python feedoracle_agent.py
```

See [feedoracle-managed-agents](https://github.com/feedoracle/feedoracle-managed-agents) for the complete integration.

### Option 4: MiroFish seed generator

```bash
pip install httpx
python seeds/generate_seed.py --scenario usdt_mica_ban
```

---

## Seed scenarios

Pre-built scenarios that generate rich, real-time seed data for MiroFish simulations:

| Scenario | What it does | Oracles used |
|---|---|---|
| `usdt_mica_ban` | USDT banned under MiCA Art. 45 — market cascade | Compliance, Risk, Macro, BTC, ETH |
| `fed_emergency_cut` | Emergency rate cut — DeFi yield explosion | Macro, Risk, Yield |
| `stablecoin_depeg` | Major stablecoin loses peg — contagion analysis | Risk, Compliance, Macro |
| `rwa_tokenization_boom` | EU RWA market opens — institutional inflows | Compliance, ETH, BASE, ARB |
| `cbdc_launch` | Digital Euro launches — stablecoin displacement | Compliance, Macro, Risk |
| `btc_halving_impact` | Post-halving supply shock — miner economics | BTC, Macro, Risk |
| `defi_hack_cascade` | Major DeFi exploit — cross-chain contagion | All blockchain oracles + Risk |
| `ai_agent_regulation` | EU regulates autonomous AI trading agents | AgentGuard, Compliance, Macro |

---

## Architecture

```
MiroFish Simulation                    OracleNet              
┌─────────────────────┐     ┌──────────────────────────────────────┐
│                     │     │                                          │
│  10,000 AI Agents   │     │  quantum_ask ──→ Neural Router       │
│  with personalities │     │       │                                │
│  and memory         │     │       ├──→ Compliance                │
│       │             │     │       ├──→ Risk                      │
│       ▼             │     │       ├──→ Macro                     │
│  Seed Data Layer    │────→│       ├──→ BTC/ETH/SOL              │
│       │             │     │       ├──→ AgentGuard (retired)      │
│       ▼             │     │       └──→ more oracles              │
│  Social Simulation  │     │                                       │
│  (Twitter + Reddit) │     │  Every response:                      │
│       │             │     │  ✓ ECDSA signed (ES256K)              │
│       ▼             │     │  ✓ Receipt fields                    │
│  Prediction Report  │     │  ✓ Blockchain-anchored               │
│                      │     │  ✓ Audit-replayable                  │
└─────────────────────┘     └──────────────────────────────────────┘
```

---

## All 102 MCP server endpoints

<details>
<summary>Compliance & Governance</summary>

```json
{"url": "https://feedoracle.io/mcp/", "name": "compliance", "tools": 26}
{"url": "https://feedoracle.io/mcp/risk/sse", "name": "risk", "tools": 13}
{"url": "https://feedoracle.io/mcp/macro/", "name": "macro", "tools": 13}
{"url": "https://feedoracle.io/guard/mcp/", "name": "agentguard", "tools": 17, "status": "retired (HTTP 404)"}
{"url": "https://feedoracle.io/ampel/mcp/", "name": "mica-ampel", "tools": 10}
```
</details>

<details>
<summary>Blockchain Oracles (13 chains)</summary>

```json
{"url": "https://tooloracle.io/eth/mcp/", "name": "ethereum", "tools": 9}
{"url": "https://tooloracle.io/solana/mcp/", "name": "solana", "tools": 9}
{"url": "https://tooloracle.io/btc/mcp/", "name": "bitcoin", "tools": 10}
{"url": "https://tooloracle.io/arbitrum/mcp/", "name": "arbitrum", "tools": 9}
{"url": "https://tooloracle.io/base/mcp/", "name": "base", "tools": 9}
{"url": "https://tooloracle.io/sui/mcp/", "name": "sui", "tools": 9}
{"url": "https://tooloracle.io/ton/mcp/", "name": "ton", "tools": 9}
{"url": "https://tooloracle.io/hedera/mcp/", "name": "hedera", "tools": 9}
{"url": "https://tooloracle.io/apt/mcp/", "name": "aptos", "tools": 9}
{"url": "https://tooloracle.io/bnb/mcp/", "name": "bnb", "tools": 9}
{"url": "https://tooloracle.io/xlm/mcp/", "name": "stellar", "tools": 9}
{"url": "https://tooloracle.io/xrpl/mcp/", "name": "xrpl", "tools": 9}
{"url": "https://tooloracle.io/flare/mcp/", "name": "flare", "tools": 9}
```
</details>

<details>
<summary>Business & Travel (on hold)</summary>

```json
{"url": "https://feedoracle.io/flight/mcp/", "name": "flights", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/hotel/mcp/", "name": "hotels", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/jobs/mcp/", "name": "jobs", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/shop/mcp/", "name": "shopping", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/news/mcp/", "name": "news", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/smart/mcp/", "name": "smart-home", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/meme/mcp/", "name": "meme", "status": "not served (HTTP 404)"}
{"url": "https://feedoracle.io/yield/mcp/", "name": "yield", "status": "not served (HTTP 404)"}
{"url": "https://tooloracle.io/invoice/mcp/", "name": "invoicing"}
{"url": "https://tooloracle.io/insurance/mcp/", "name": "insurance"}
{"url": "https://tooloracle.io/hr/mcp/", "name": "hr"}
{"url": "https://tooloracle.io/ecommerce/mcp/", "name": "ecommerce"}
```
</details>

<details>
<summary>Intelligence & SEO (6 servers)</summary>

```json
{"url": "https://tooloracle.io/rank/mcp/", "name": "seo", "tools": 13}
{"url": "https://tooloracle.io/lead/mcp/", "name": "leads"}
{"url": "https://tooloracle.io/event/mcp/", "name": "events", "status": "not served (HTTP 404)"}
{"url": "https://tooloracle.io/map/mcp/", "name": "maps"}
{"url": "https://tooloracle.io/legal/mcp/", "name": "legal"}
{"url": "https://tooloracle.io/change/mcp/", "name": "changelog"}
```
</details>

Full live catalog: [tooloracle.io/assets/catalog.json](https://tooloracle.io/assets/catalog.json)

---

## How seed generation works

```python
# seeds/generate_seed.py
from scenarios import SCENARIOS
import httpx, json

def generate_seed(scenario_name: str) -> dict:
    scenario = SCENARIOS[scenario_name]
    seed = {"scenario": scenario_name, "timestamp": now(), "data": {}}

    for oracle in scenario["oracles"]:
        # Note (2026-12-10): this HTTP route answers 404 and quantum_ask is on hold
        # Each oracle call returns signed, evidence-grade data
        response = httpx.post(f"https://feedoracle.io/oraclenet/quantum_ask", json={
            "question": oracle["question"],
            "context": scenario_name
        })
        result = response.json()
        seed["data"][oracle["name"]] = {
            "evidence": result["evidence"],
            "signature": result["signature"],
            "pack_id": result.get("pack_id"),
        }

    return seed
```

The generated seed file drops into MiroFish's `input/source_files/` directory. Each agent in the simulation can query oracle data through MiroFish's tool system.

---

## Claude Managed Agents integration

Deploy a full compliance intelligence agent on Anthropic's infrastructure:

```bash
curl https://api.anthropic.com/v1/agents \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "name": "FeedOracle MiroFish Seed Agent",
    "model": "claude-sonnet-4-6",
    "tools": [{"type": "agent_toolset_20260401"}],
    "mcp_servers": [
      {"type": "url", "url": "https://feedoracle.io/mcp/", "name": "compliance"},
      {"type": "url", "url": "https://feedoracle.io/mcp/risk/sse", "name": "risk"},
      {"type": "url", "url": "https://feedoracle.io/mcp/macro/", "name": "macro"},
      {"type": "url", "url": "https://tooloracle.io/btc/mcp/", "name": "bitcoin"}
    ]
  }'
```

Full integration: [feedoracle/feedoracle-managed-agents](https://github.com/feedoracle/feedoracle-managed-agents)

---

## Cost

| Component | Price |
|---|---|
| OracleNet MCP servers | **Free** (no key; free tools only, tools on hold are not available) |
| Managed Agents runtime | $0.08/session hour (Anthropic) |
| MiroFish | Free (open source) |

---

## Links

| | |
|---|---|
| OracleNet | [tooloracle.io](https://tooloracle.io) |
| FeedOracle | [feedoracle.io](https://feedoracle.io) |
| MiroFish | [github.com/666ghj/MiroFish](https://github.com/666ghj/MiroFish) |
| Managed Agents | [feedoracle/feedoracle-managed-agents](https://github.com/feedoracle/feedoracle-managed-agents) |
| MCP Registry | [io.feedoracle/compliance](https://registry.modelcontextprotocol.io) |
| Chiark Score | [chiark.ai](https://chiark.ai) |
| Live Catalog | [catalog.json](https://tooloracle.io/assets/catalog.json) |
| OracleNet Cockpit | [cockpit.json](https://tooloracle.io/oraclenet/cockpit.json) |

---

## License

MIT — Built by [FeedOracle Technologies](https://feedoracle.io)
