# Sophia — Philosophical MAS

## What This Is

A hierarchical multi-agent debate system for rigorous philosophical inquiry. Specialized agents engage in structured dialectical debate (Greek tradition: thesis/antithesis/synthesis), each powered by the DeepSeek API. Agents consume MCP-compatible tools for evidence retrieval (source texts, academic databases). The system produces a full debate transcript plus a moderator synthesis — not monolithic LLM output, but contested, sourced, and synthesized reasoning.

## Core Value

Produce well-reasoned, evidence-backed answers to philosophical questions that survive adversarial scrutiny — something no single model prompt can deliver.

## Requirements

### Validated

- ✓ Agent abstraction with DeepSeek chat API wrapper — existing (mas-demo)
- ✓ Orchestrator with composable message-routing patterns — existing (mas-demo)
- ✓ Environment-based API key management — existing (mas-demo)

### Active

- [ ] Hierarchical agent architecture (Arbiter → Proponent/Opponent → Researcher)
- [ ] MCP client integration — agents consume MCP-compatible tools for evidence retrieval
- [ ] Dialectical debate protocol with configurable rounds
- [ ] Moderator synthesis agent — produces balanced final analysis from debate transcript
- [ ] Philosophical domain specialization — Kantian source retrieval, chain-of-thought reasoning
- [ ] Configurable debate parameters (rounds, temperature, model per agent role)

### Out of Scope

- Web search provider integration — MCP servers are external; we only build the client
- UI/frontend — CLI-only system
- Multi-user/session support — single debate at a time
- Real-time streaming responses — batch mode (full rounds, then output)

## Context

**Existing codebase** (`mas-demo/`): A working MAS demo with Agent class (DeepSeek API wrapper with role + history), Orchestrator class (broadcast, pipeline, debate, delegate patterns), and CLI entry point.

**DeepSeek API**: OpenAI SDK compatible, base URL `https://api.deepseek.com`, models available: `deepseek-chat` (V3), `deepseek-reasoner` (R1), `deepseek-v4-pro`/`deepseek-v4-flash` (V4).

**MCP (Model Context Protocol)**: JSON-RPC based protocol. Agents act as MCP clients connecting to external MCP servers (e.g., web search, document stores). Uses `mcp` Python SDK for client implementation.

**Philosophical domain**: Kantian epistemology (transcendental knowledge, synthetic a priori, categories of understanding). System must handle source text retrieval (Critique of Pure Reason, etc.) and original chain-of-thought reconstruction.

## Constraints

- **Tech stack**: Python (existing), DeepSeek API via OpenAI SDK, MCP Python SDK
- **MCP protocol**: Agents are MCP clients — consume tools, don't expose them
- **Architecture**: Hierarchical — Arbiter coordinates debate, agents have fixed roles
- **Domain**: Starts with Kant, designed to generalize to any philosophical tradition
- **Output**: CLI text — debate transcript + synthesis summary
- **Performance**: Single-user, batch mode (not streaming), response latency acceptable (< 60s per round)

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Python + OpenAI SDK for DeepSeek | Already working, no reason to switch | ✓ Good |
| MCP client-only (not server) | User needs agents to fetch evidence; exposing as server is future work | — Pending |
| Hierarchical (not flat) agent topology | Debate needs a moderator above debaters; research feeds both sides | — Pending |
| Synthesis + transcript output | User wants to audit the reasoning, not just read the answer | — Pending |
| Configuration-driven debate design | Different philosophical questions need different debate structures | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition:**
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone:**
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-05-13 after initialization*
