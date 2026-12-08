# AI Automation & Multi-Agent Architecture Portfolio

🌐 **Language / زبان:** **English** | [فارسی (Persian)](./README-fa.md)

A curated, sanitized showcase of production-grade **AI Agent Architectures**, **Deterministic Guardrail Middleware**, **Self-Healing Multi-Agent CI/CD**, **Persistent CRM Memory Engines**, and **Revenue Operations (RevOps) Micro-Automations**.

> **Security & Privacy Notice:** All repositories, code snippets, schemas, and architectural case studies in this portfolio are fully sanitized. Zero PII, live credentials, or private domain references are included.

---

## 🛠️ Tech Stack Overview

| Layer | Technologies & Patterns | Primary Use Case |
| :--- | :--- | :--- |
| **Orchestration & Agents** | Python 3.11+, GitHub Actions Matrix, Async Subagents | Parallel multi-agent handoffs, self-healing CI retries |
| **Safety & Compliance** | Deterministic JSON Schema Validation, Regex/AST Gateways | Pre-execution & post-generation guardrails, human escalation |
| **Memory & State** | JSON Schema State Machines, Event-Sourced CRM Logs | Persistent B2B lead tracking, behavioral guardrails |
| **RevOps & Webhooks** | Python Webhooks, HMAC-SHA256, Google Sheets API | Order-to-dispatch ledgers, real-time seller alerts |
| **Documentation & Modeling** | Mermaid.js (`flowchart`, `sequenceDiagram`), Bilingual Markdown | System architecture specs, ATS-ready technical assets |

---

## 📂 Repository Structure

- `01-guardrail-middleware/guardrail_auditor.py` — Dual-stage deterministic compliance & escalation engine
- `02-multi-agent-orchestrator/agent_handoff.yml` — Parallel matrix agent CI/CD workflow with self-healing retries
- `03-agent-memory-engine/memory_schema.json` — Persistent B2B lead state machine & guardrail schema
- `04-order-dispatch-automation/order_webhook_handler.py` — Lean webhook-to-ledger & dispatch alert handler
- `assets/profile-and-resume.md` — Bilingual (EN/FA) LinkedIn & ATS-ready Resume assets

---

## 🏗️ Architectural Case Studies

### 1. Dual-Stage AI Guardrail & Compliance Middleware

**Problem:** Autonomous LLM agents executing external tool calls or generating customer-facing responses risk policy violations, PII leakage, or malformed outputs when left to probabilistic checks alone.  
**Solution:** A deterministic two-gate middleware (`01-guardrail-middleware/guardrail_auditor.py`) that validates structured JSON payloads **before** tool execution and **after** response generation, routing high-risk or ambiguous edge cases to a human-in-the-loop (HITL) escalation queue.

```mermaid
flowchart LR
    A["Agent Intent / Payload (JSON)"] --> B{"Pre-Execution Gate"}
    B -- "Schema & Policy Pass" --> C["Tool / LLM Execution"]
    B -- "Policy Violation" --> D["Block & Log Audit Event"]
    C --> E{"Post-Generation Gate"}
    E -- "Clean & Compliant" --> F["Deliver Response"]
    E -- "High-Risk / Ambiguous" --> G["Human Escalation Queue (HITL)"]
    E -- "PII / Format Failure" --> H["Deterministic Redaction & Retry"]
```

---

### 2. Autonomous Multi-Agent Orchestrator & Self-Healing CI

**Problem:** Sequential single-agent pipelines bottleneck on complex tasks and fail silently when transient API errors, schema drifts, or partial outputs occur.  
**Solution:** A GitHub Actions matrix orchestrator (`02-multi-agent-orchestrator/agent_handoff.yml`) that dispatches specialized agents in parallel, passes immutable JSON artifacts between stages, runs deterministic verification, and triggers bounded self-healing retries before failing.

```mermaid
flowchart TD
    A["Trigger: Dispatch / Push"] --> B["Matrix Fan-Out (Research, Code, QA)"]
    B --> C["Artifact Handoff (JSON Outputs)"]
    C --> D{"Deterministic Verification"}
    D -- "All Checks Pass" --> E["Merge & Publish Release"]
    D -- "Transient / Fixable Error" --> F{"Retry Budget Remaining?"}
    F -- "Yes" --> G["Self-Healing Patch & Re-Run"]
    G --> D
    F -- "No" --> H["Notify Maintainer & Halt"]
```

---

### 3. Persistent Agent Memory & CRM Pipeline

**Problem:** Stateless conversational agents lose B2B lead context across sessions, repeat qualification questions, or violate stage-specific communication boundaries.  
**Solution:** A versioned JSON state schema (`03-agent-memory-engine/memory_schema.json`) that tracks lead qualification stages, enforces behavioral guardrails per stage, and logs every state transition with an immutable audit trail.

```mermaid
sequenceDiagram
    participant Lead as "B2B Lead"
    participant Agent as "Conversational Agent"
    participant Memory as "Memory Engine (JSON Schema)"
    participant CRM as "CRM & Escalation Store"
    Lead->>Agent: "Inbound Inquiry / Follow-up"
    Agent->>Memory: "Load Lead State & Guardrails"
    Memory-->>Agent: "Stage: QUALIFYING + Allowed Actions"
    Agent->>Lead: "Policy-Compliant Response"
    Agent->>Memory: "Validate & Commit State Transition"
    Memory->>CRM: "Sync Updated Lead Record & Audit Log"
```

---

### 4. Lean Order-to-Dispatch Micro-Automation

**Problem:** Small-to-midsize commerce operations often over-engineer order routing with heavy middleware, leading to fragile syncs and delayed seller fulfillment notifications.  
**Solution:** A zero-bloat Python webhook handler (`04-order-dispatch-automation/order_webhook_handler.py`) that verifies HMAC signatures, normalizes order payloads, appends idempotent rows to a Google Sheets ledger, and dispatches instant seller alerts.

```mermaid
flowchart LR
    A["Storefront Order Webhook"] --> B{"HMAC Signature & Schema Check"}
    B -- "Invalid" --> C["Reject (401 / 422)"]
    B -- "Valid" --> D["Normalize & Deduplicate Order ID"]
    D --> E["Append to Google Sheets Ledger"]
    D --> F["Send Instant Seller Dispatch Alert"]
    E --> G["Return 200 OK (Idempotent Ack)"]
    F --> G
```

---

## 📄 Career & Profile Assets

ATS-optimized English and Persian resume templates, LinkedIn headlines, and project summaries are available in [`assets/profile-and-resume.md`](./assets/profile-and-resume.md).
