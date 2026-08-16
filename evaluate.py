import json

from app.models import SupportTicket
from app.classifier import classify_ticket


def load_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    tickets = load_json("data/sample_tickets.json")
    expected = load_json("data/expected_outputs.json")

    expected_by_id = {
        item["id"]: item
        for item in expected
    }

    total = len(tickets)

    category_correct = 0
    urgency_correct = 0
    team_correct = 0
    review_correct = 0

    print("\nAI Support Ticket Evaluation")
    print("=" * 60)

    for ticket_data in tickets:
        ticket = SupportTicket(
            subject=ticket_data["subject"],
            body=ticket_data["body"]
        )

        result = classify_ticket(ticket)
        expected_result = expected_by_id[ticket_data["id"]]

        category_ok = (
            result.category == expected_result["expected_category"]
        )

        urgency_ok = (
            result.urgency == expected_result["expected_urgency"]
        )

        team_ok = (
            result.assigned_team == expected_result["expected_team"]
        )

        review_ok = (
            result.human_review == expected_result["human_review"]
        )

        if category_ok:
            category_correct += 1

        if urgency_ok:
            urgency_correct += 1

        if team_ok:
            team_correct += 1

        if review_ok:
            review_correct += 1

        print(
            f"Ticket {ticket_data['id']:02d} | "
            f"Category: {'PASS' if category_ok else 'FAIL'} | "
            f"Urgency: {'PASS' if urgency_ok else 'FAIL'} | "
            f"Team: {'PASS' if team_ok else 'FAIL'} | "
            f"Review: {'PASS' if review_ok else 'FAIL'}"
        )

    category_accuracy = category_correct / total
    urgency_accuracy = urgency_correct / total
    team_accuracy = team_correct / total
    review_accuracy = review_correct / total

    overall_accuracy = (
        category_accuracy
        + urgency_accuracy
        + team_accuracy
        + review_accuracy
    ) / 4

    print("\n" + "=" * 60)
    print("Evaluation Summary")
    print("=" * 60)

    print(f"Total tickets:       {total}")
    print(f"Category accuracy:   {category_accuracy:.2%}")
    print(f"Urgency accuracy:    {urgency_accuracy:.2%}")
    print(f"Routing accuracy:    {team_accuracy:.2%}")
    print(f"Review accuracy:     {review_accuracy:.2%}")
    print(f"Overall accuracy:    {overall_accuracy:.2%}")


if __name__ == "__main__":
    main()