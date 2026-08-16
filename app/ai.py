import os

from dotenv import load_dotenv
from openai import OpenAI

from .models import SupportTicket


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY was not found. Check your .env file."
    )

client = OpenAI(api_key=api_key)


def classify_with_ai(ticket: SupportTicket) -> str:
    prompt = f"""
You are a customer support ticket classifier.

Analyze this support ticket.

Subject:
{ticket.subject}

Body:
{ticket.body}

Classify it into ONE of these categories:
- Technical Issue
- Billing & Payments
- Account & Login
- Product/Feature Request
- Security
- General Support

Also determine urgency:
- Critical
- High
- Medium
- Low

Return a concise explanation containing:
Category:
Urgency:
Confidence:
Reason:

Confidence must be between 0.0 and 1.0.

If the ticket is vague or does not contain enough information,
use a low confidence score and classify it as General Support.
"""

    response = client.responses.create(
        model="gpt-5.6",
        input=prompt
    )

    return response.output_text