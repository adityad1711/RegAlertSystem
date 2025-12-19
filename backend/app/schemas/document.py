from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum

class RegulatorEnum(str, Enum):
    RBI = "RBI"
    IRDAI = "IRDAI"
    SEBI = "SEBI"
    MEITY = "MeitY"

class AudienceEnum(str, Enum):
    BANK = "Bank"
    NBFC = "NBFC"
    INSURER = "Insurer"
    AMI = "AMI"
    INTERMEDIARY = "Intermediary"
    FINTECH = "Fintech"
    IT_PROVIDER = "IT Provider"

class DocumentMetadata(BaseModel):
    regulator: Optional[RegulatorEnum] = None
    doc_title: Optional[str] = None
    effective_date: Optional[str] = None
    target_audiences: List[AudienceEnum] = Field(default_factory=list)
    slack_channel: Optional[str] = None

class PageReference(BaseModel):
    page_number: int
    text_excerpt: str

class ExtractedInfo(BaseModel):
    who_affected: str = Field(description="Who this regulation affects")
    what_changed: str = Field(description="Summary of changes")
    compliance_timeline: str = Field(description="Deadlines and timelines")
    risk_penalties: str = Field(description="Risks and penalties, or 'Not specified in this document'")
    page_references: List[PageReference] = Field(default_factory=list)

class DocumentUploadResponse(BaseModel):
    document_id: str
    extracted_info: ExtractedInfo
    metadata: DocumentMetadata
    status: str

class SlackDeliveryRequest(BaseModel):
    document_id: str
    channel: str

class SlackDeliveryResponse(BaseModel):
    success: bool
    message: str
    slack_message_ts: Optional[str] = None
