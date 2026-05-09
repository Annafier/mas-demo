# Multi-Agent System Demo (DeepSeek-powered)

A lightweight, educational MAS project that demonstrates how multiple AI agents
collaborate, debate, and delegate using the DeepSeek API.

## How It Works

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Agent A    │    │   Agent B    │    │   Agent C    │
│  (Optimist)  │    │ (Pessimist)  │    │ (Pragmatist) │
└──────┬───────┘    └──────┬───────┘    └──────┬───────┘
       │                   │                   │
       └───────────────────┼───────────────────┘
                           │
                    ┌──────▼──────┐
                    │ Orchestrator │  ← routes messages, collects answers
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  DeepSeek   │
                    │    API      │
                    └─────────────┘
```

Each **Agent** is a thin wrapper around the DeepSeek chat API with:
- A **role** (system prompt) that defines its personality and expertise
- A sliding **history** window so it remembers the conversation
- A configurable **temperature** for creativity control

The **Orchestrator** connects agents via four communication patterns:

| Pattern     | What it does                                      |
|------------|---------------------------------------------------|
| Broadcast  | Same question → all agents (parallel)             |
| Pipeline   | A → B → C (each refines the previous output)      |
| Debate     | Agents critique each other in rounds              |
| Delegate   | A manager picks the right specialist for the job  |

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env and paste your DeepSeek API key
python main.py
```

Get a key at: https://platform.deepseek.com/api_keys

## Files

| File | Purpose |
|------|---------|
| `mas/agent.py`      | Agent class — wraps DeepSeek chat API |
| `mas/orchestrator.py` | Orchestrator — message routing patterns |
| `main.py`           | Runnable examples (broadcast, pipeline, debate, delegate) |

## Key Takeaway

The "intelligence" comes from the LLM. The MAS layer is thin — it's just
**routing messages with the right context**. Once you understand that, you can
build arbitrarily complex agent topologies.
