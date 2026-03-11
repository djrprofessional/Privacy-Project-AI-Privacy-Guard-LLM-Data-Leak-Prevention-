# AI Privacy Guard

A FastAPI service that scans prompts for obvious personal and sensitive data, redacts matches, and returns an explainable risk summary.

## Why this is useful
Teams adopting generative AI need lightweight guardrails before sending prompts to third-party models or internal copilots.

## Features
- Regex-based detection for email, SSN, phone, and payment-card patterns
- Prompt redaction
- Risk scoring and policy notes
- Audit-style JSON response for workflow integration

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8002
```

## Demo request
```bash
curl -X POST http://127.0.0.1:8002/inspect   -H "Content-Type: application/json"   -d '{"prompt": "Summarize Jane Roe SSN 123-45-6789 and email jane@example.com"}'
```
