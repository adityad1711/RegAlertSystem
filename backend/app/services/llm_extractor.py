"""
LLM-based information extraction service.
Extracts structured compliance information from regulatory documents.
"""
import json
from typing import List, Dict
from app.schemas.document import ExtractedInfo, DocumentMetadata, PageReference

class LLMExtractor:
    """Service for extracting structured information using LLMs."""

    def __init__(self):
        # TODO: Initialize LLM client (OpenAI, Anthropic, etc.)
        # Will be configured via environment variables
        pass

    async def extract_info(
        self,
        pages: List[Dict[str, any]],
        metadata: DocumentMetadata
    ) -> ExtractedInfo:
        """
        Extract structured compliance information from document text.

        Args:
            pages: List of page dictionaries with page_number and text
            metadata: Document metadata including regulator, title, etc.

        Returns:
            ExtractedInfo object with structured compliance data
        """
        # Combine all page text for analysis
        full_text = "\n\n".join([
            f"[Page {p['page_number']}]\n{p['text']}"
            for p in pages
        ])

        # TODO: Implement actual LLM extraction
        # This is a placeholder that will be replaced with real LLM calls

        # Stub response for now
        extracted_info = ExtractedInfo(
            who_affected="Banks, NBFCs, and Payment System Providers",
            what_changed="New guidelines for digital lending platforms and compliance requirements for customer data protection",
            compliance_timeline="Implementation required by March 31, 2024",
            risk_penalties="Not specified in this document",
            page_references=[
                PageReference(
                    page_number=1,
                    text_excerpt="All regulated entities must comply..."
                )
            ]
        )

        return extracted_info

    def _build_extraction_prompt(
        self,
        text: str,
        metadata: DocumentMetadata
    ) -> str:
        """
        Build the prompt for LLM extraction.

        Returns a detailed prompt with JSON schema and guardrails.
        """
        prompt = f"""You are analyzing a regulatory document from {metadata.regulator or 'a financial regulator'}.

Extract the following information in JSON format:

1. **who_affected**: Which entities/organizations are affected by this regulation
2. **what_changed**: Summary of the key regulatory changes or requirements
3. **compliance_timeline**: Any deadlines, effective dates, or implementation timelines
4. **risk_penalties**: Penalties, fines, or risks of non-compliance (ONLY if explicitly mentioned; otherwise say "Not specified in this document")
5. **page_references**: List of relevant page numbers with brief excerpts

IMPORTANT GUARDRAILS:
- Only extract information that is EXPLICITLY stated in the document
- For risk_penalties, if not mentioned, you MUST respond with "Not specified in this document"
- Include page numbers for all key findings
- Be concise but accurate
- Do not hallucinate or infer information not in the text

Document text:
{text}

Respond with valid JSON matching this structure:
{{
  "who_affected": "...",
  "what_changed": "...",
  "compliance_timeline": "...",
  "risk_penalties": "...",
  "page_references": [
    {{"page_number": 1, "text_excerpt": "..."}}
  ]
}}
"""
        return prompt
