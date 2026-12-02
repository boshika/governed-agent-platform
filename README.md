# Governed Agent Platform

A small, working AI agent platform with governance built in: a multi-cloud model gateway, permission-aware RAG, a two-framework multi-agent system over A2A, an eval-based release gate, and a model whitelisting evaluator.

Built on public or invented data only. Runs on free tiers (budget under $10).

## What's inside

| Folder | Project | Proves |
| --- | --- | --- |
| `gateway/` | Multi-cloud AI gateway: model allowlist, team budgets, guardrails, compliance log, cache | Platform architecture, cost control, governance in code |
| `rag/` | Permission-aware RAG with citations | Retrieval design, access control, retrieval evaluation |
| `agents/` | ADK customer agent + LangGraph refund agent over A2A, refund-limit callback, human approval, tracing | Multi-agent design, interoperability, policy enforced in code |
| `evals/` | Evalsets, trajectory evals, CI release gate | Evals and release gates |
| `model-evaluator/` | Same test suite across models, approval scorecard | Model selection and red teaming |

## Architecture

See [docs/architecture.md](docs/architecture.md). Decisions are recorded in [docs/adr/](docs/adr/). Threats and controls: [docs/threat-model.md](docs/threat-model.md).

## Results

_To fill in as each project is built: hit rate, eval scores, latency, cost per request, blocked attacks._

## Demo

_3-minute video link goes here._

## Run it

1. Copy `.env.example` to `.env` and add your own keys. Never commit `.env`.
2. `pip install -r requirements.txt`
3. See each folder's README.
