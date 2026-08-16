TEAM_MAPPING = {
    "Technical Issue": "Technical Support",
    "Billing & Payments": "Billing Team",
    "Account & Login": "Account Support",
    "Product/Feature Request": "Product Team",
    "Security": "Security Team",
    "General Support": "General Support Team",
}


def route_ticket(category: str, confidence: float) -> tuple[str, bool]:

    # Very low confidence → send directly to human review
    if confidence < 0.60:
        return "Human Review", True

    # Find the appropriate team
    team = TEAM_MAPPING.get(
        category,
        "General Support Team"
    )

    # Medium confidence → route but also flag for review
    if confidence < 0.80:
        return team, True

    # High confidence → automatic routing
    return team, False