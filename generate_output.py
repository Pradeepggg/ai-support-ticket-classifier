import json

from app.models import SupportTicket
from app.classifier import classify_ticket


def main():
    with open("data/sample_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    output = []

    for ticket_data in tickets:
        ticket = SupportTicket(
            subject=ticket_data["subject"],
            body=ticket_data["body"]
        )

        result = classify_ticket(ticket)

        output.append({
            "id": ticket_data["id"],
            "subject": ticket_data["subject"],
            "body": ticket_data["body"],
            "category": result.category,
            "urgency": result.urgency,
            "confidence": result.confidence,
            "assigned_team": result.assigned_team,
            "human_review": result.human_review,
            "reason": result.reason
        })

    with open(
        "data/classified_outputs.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(output, file, indent=2)

    print("Classified output generated successfully.")
    print(f"Total tickets processed: {len(output)}")


if __name__ == "__main__":
    main()