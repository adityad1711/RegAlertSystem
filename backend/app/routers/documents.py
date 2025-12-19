from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional, List
import uuid
from app.schemas.document import (
    DocumentUploadResponse,
    DocumentMetadata,
    RegulatorEnum,
    AudienceEnum,
    SlackDeliveryRequest,
    SlackDeliveryResponse
)
from app.services.pdf_processor import PDFProcessor
from app.services.llm_extractor import LLMExtractor
from app.services.slack_notifier import SlackNotifier

router = APIRouter()

# Initialize services
pdf_processor = PDFProcessor()
llm_extractor = LLMExtractor()
slack_notifier = SlackNotifier()

@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    regulator: Optional[str] = Form(None),
    doc_title: Optional[str] = Form(None),
    effective_date: Optional[str] = Form(None),
    target_audiences: Optional[str] = Form(None),  # Comma-separated
    slack_channel: Optional[str] = Form(None),
):
    """
    Upload and process a regulatory document.

    Extracts text, analyzes with LLM, and returns structured information.
    """
    # Validate file type
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    # Generate document ID
    document_id = str(uuid.uuid4())

    try:
        # Read file content
        content = await file.read()

        # Extract text from PDF
        extracted_text = await pdf_processor.extract_text(content, file.filename)

        # Parse metadata
        audiences = []
        if target_audiences:
            audiences = [aud.strip() for aud in target_audiences.split(',')]

        metadata = DocumentMetadata(
            regulator=regulator,
            doc_title=doc_title or file.filename,
            effective_date=effective_date,
            target_audiences=audiences,
            slack_channel=slack_channel
        )

        # Extract information using LLM
        extracted_info = await llm_extractor.extract_info(
            extracted_text,
            metadata
        )

        return DocumentUploadResponse(
            document_id=document_id,
            extracted_info=extracted_info,
            metadata=metadata,
            status="processed"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@router.post("/send-to-slack", response_model=SlackDeliveryResponse)
async def send_to_slack(request: SlackDeliveryRequest):
    """
    Send processed document information to Slack.
    """
    try:
        result = await slack_notifier.send_notification(
            request.document_id,
            request.channel
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error sending to Slack: {str(e)}")
