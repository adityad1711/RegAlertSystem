# Regulatory Alert System

An intelligent system for analyzing regulatory documents (RBI, IRDAI, SEBI, MeitY) and automatically sending structured compliance alerts to Slack.

## Overview

This system extracts key compliance information from regulatory PDFs and delivers actionable insights to relevant teams via Slack, helping organizations stay on top of regulatory changes.

## Key Features

### Document Processing
- Upload regulatory PDFs from multiple Indian regulators
- Automatic text extraction with OCR fallback for scanned documents
- Page-level chunking for accurate citations

### Intelligent Analysis
- LLM-powered extraction of compliance information:
  - **Who it affects**: Target audience identification
  - **What changed**: Summary of regulatory changes
  - **Timelines to comply**: Deadlines and implementation dates
  - **Risk of non-compliance**: Fines and penalties (only if explicitly mentioned)
  - **Page references**: Source citations for transparency

### Metadata & Categorization
- Regulator selection (RBI/IRDAI/SEBI/MeitY)
- Document title (auto-extracted from PDF metadata)
- Effective date tracking
- Audience presets (Bank, NBFC, Insurer, AMI, Intermediary, Fintech, IT provider)

### Slack Integration
- Direct delivery to specified Slack channels
- Structured, readable notifications
- Preview before sending

## Architecture

```
┌─────────────┐
│   Next.js   │  Frontend UI
│  Frontend   │  - Upload interface
└──────┬──────┘  - Form fields
       │         - Preview
       ↓
┌─────────────┐
│   FastAPI   │  Processing Backend
│   Backend   │  - PDF extraction
└──────┬──────┘  - LLM analysis
       │         - Slack delivery
       ↓
┌─────────────┐
│    Slack    │  Notification Delivery
└─────────────┘
```

### Tech Stack

- **Frontend**: Next.js with TypeScript
- **Backend**: FastAPI (Python)
- **PDF Processing**: pypdf/pdfplumber with OCR fallback
- **LLM Integration**: Structured JSON extraction with guardrails
- **Notifications**: Slack Webhooks/Bot API

## Project Structure

```
reg-alert-system/
├── frontend/          # Next.js application
├── backend/           # FastAPI application
│   ├── app/          # Application code
│   └── tests/        # Test suite
└── docs/             # Documentation
```

## Getting Started

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.10+ (for backend)
- Slack workspace with webhook/bot access

### Installation

Instructions coming soon...

## Guardrails & Reliability

- **JSON Schema Validation**: Strict output format enforcement
- **Page Citations**: All extracted facts linked to source pages
- **Explicit Handling**: "Not specified" for absent information (prevents hallucination)
- **Chunked Processing**: Page-level indexing for accurate attribution

## License

TBD
