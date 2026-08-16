from fastapi import FastAPI
from typing import List
import json

from .models import SupportTicket
from .classifier import classify_ticket


app = FastAPI(
    title="AI Support Ticket Classifier & Router",
    description="Classifies, prioritizes, and routes customer support tickets.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Support Ticket Classifier is running"
    }


@app.post("/classify")
def classify(ticket: SupportTicket):
    result = classify_ticket(ticket)
    return result


@app.post("/classify/batch")
def classify_batch(tickets: List[SupportTicket]):
    results = []

    for ticket in tickets:
        result = classify_ticket(ticket)
        results.append(result)

    return {
        "total_tickets": len(tickets),
        "results": results
    }


@app.post("/classify/sample")
def classify_sample_tickets():
    with open("data/sample_tickets.json", "r", encoding="utf-8") as file:
        tickets_data = json.load(file)

    results = []

    for ticket_data in tickets_data:
        ticket = SupportTicket(
            subject=ticket_data["subject"],
            body=ticket_data["body"]
        )

        result = classify_ticket(ticket)

        results.append({
            "id": ticket_data["id"],
            "subject": ticket_data["subject"],
            "classification": result
        })

    return {
        "total_tickets": len(tickets_data),
        "results": results
    }