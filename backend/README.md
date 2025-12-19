# Backend API

FastAPI backend for processing regulatory documents and extracting compliance information.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. Run the development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000

## API Documentation

Interactive API docs available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── routers/             # API route handlers
│   │   └── documents.py     # Document processing endpoints
│   ├── services/            # Business logic
│   │   ├── pdf_processor.py # PDF text extraction
│   │   ├── llm_extractor.py # LLM-based analysis
│   │   └── slack_notifier.py # Slack integration
│   ├── schemas/             # Pydantic models
│   │   └── document.py      # Request/response schemas
│   ├── models/              # Database models (if needed)
│   └── utils/               # Utility functions
├── tests/                   # Test suite
└── requirements.txt         # Python dependencies
```

## Key Endpoints

### POST /api/documents/upload
Upload and process a regulatory PDF document.

**Form Data:**
- `file`: PDF file (required)
- `regulator`: Regulator name (optional)
- `doc_title`: Document title (optional)
- `effective_date`: Effective date (optional)
- `target_audiences`: Comma-separated audiences (optional)
- `slack_channel`: Target Slack channel (optional)

**Response:** Extracted compliance information with page references

### POST /api/documents/send-to-slack
Send processed document to Slack channel.

**JSON Body:**
```json
{
  "document_id": "uuid",
  "channel": "#regulatory-alerts"
}
```

## Development

Run tests:
```bash
pytest
```

Format code:
```bash
black app/
```

Lint:
```bash
flake8 app/
```
