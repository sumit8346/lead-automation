# System Design: AI-Powered Lead Automation System

## Architecture Overview

The system consists of several integrated components to capture, process, enrich, classify, and store lead information efficiently. The architecture is designed to handle automated workflows without manual intervention.

```text
+-----------+        +------------+        +-------------+
|  Client   |        |    n8n     |        | FastAPI     |
| (Webhook) | -----> | (Workflow) | -----> | App         |
+-----------+        +------------+        +-------------+
                           |                     |
                           |                     v
                           |               +-----------+
                           |               | AI Models/|
                           |               | Logic     |
                           |               +-----------+
                           v
                    +--------------+
                    | Google Sheets|
                    +--------------+
                           |
                           v
                    +--------------+
                    |    Slack     |
                    +--------------+
```

## Scalability
To handle 1000+ leads/hour:
- **Redis + Celery Queue**: The FastAPI app could offload long-running or computationally heavy enrichment and classification tasks to asynchronous Celery workers backed by a Redis message broker.
- **Horizontal Worker Scaling**: Both the API layer (FastAPI via Gunicorn/Uvicorn workers) and background tasks (Celery workers) can be scaled horizontally. For a Kubernetes setup, autoscaling can dynamically provision more pods based on CPU or queue size.

## Reliability
- **Retry with Exponential Backoff**: n8n workflow nodes and any message consumers should be configured to retry failures (e.g. transient API errors, network issues) with exponential backoff.
- **Dead-letter Queue (DLQ)**: Lead events that fail repeatedly will be routed to a DLQ for manual inspection, ensuring no data loss.
- **Rate Limiting**: To protect third-party APIs (e.g. Google Sheets, Slack), rate limits can be enforced at the API or worker level to avoid exceeding quotas.
- **Idempotency**: Processing should be idempotent. E.g., duplicate webhooks should update existing lead records rather than creating duplicates, likely verified via an `email` or `lead_id` check.

## Component Details

1. **Webhook Trigger**: Receives the raw JSON data.
2. **n8n Workflow**: Orchestrates the pipeline—calls APIs, stores results, sends notifications.
3. **FastAPI**: Provides `/enrich` and `/classify` endpoints to process domain-specific logic.
4. **Google Sheets**: Acts as simple, structured, non-relational storage for the business team.
5. **Slack**: Provides real-time team notification for the sales pipeline.
