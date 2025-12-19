"""
Slack notification service.
Handles sending formatted messages to Slack channels.
"""
from typing import Optional
from app.schemas.document import SlackDeliveryResponse

class SlackNotifier:
    """Service for sending notifications to Slack."""

    def __init__(self):
        # TODO: Initialize Slack client
        # Will be configured via environment variables (webhook URL or bot token)
        pass

    async def send_notification(
        self,
        document_id: str,
        channel: str
    ) -> SlackDeliveryResponse:
        """
        Send a formatted notification to Slack.

        Args:
            document_id: ID of the processed document
            channel: Slack channel to send to

        Returns:
            SlackDeliveryResponse with success status
        """
        # TODO: Implement actual Slack API call
        # This is a placeholder

        # Stub response
        return SlackDeliveryResponse(
            success=True,
            message="Notification sent to Slack (stub implementation)",
            slack_message_ts=None
        )

    def _format_message(
        self,
        extracted_info,
        metadata
    ) -> dict:
        """
        Format the extracted information as a Slack Block Kit message.

        Returns a Slack message payload with structured blocks.
        """
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"🚨 New Regulatory Alert: {metadata.doc_title}",
                }
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*Regulator:*\n{metadata.regulator}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Effective Date:*\n{metadata.effective_date or 'TBD'}"
                    }
                ]
            },
            {
                "type": "divider"
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Who it affects:*\n{extracted_info.who_affected}"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*What changed:*\n{extracted_info.what_changed}"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Timeline to comply:*\n{extracted_info.compliance_timeline}"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Risk/Penalties:*\n{extracted_info.risk_penalties}"
                }
            }
        ]

        # Add page references if available
        if extracted_info.page_references:
            refs_text = "\n".join([
                f"• Page {ref.page_number}: _{ref.text_excerpt}_"
                for ref in extracted_info.page_references[:3]  # Limit to first 3
            ])
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Key References:*\n{refs_text}"
                }
            })

        return {
            "blocks": blocks,
            "text": f"New regulatory alert: {metadata.doc_title}"  # Fallback text
        }
