from .models import SupportTicket, ClassificationResult
from .router import route_ticket


def classify_ticket(ticket: SupportTicket) -> ClassificationResult:
    text = f"{ticket.subject} {ticket.body}".lower()

    category = "General Support"
    urgency = "Medium"
    confidence = 0.50
    reason = "The ticket does not clearly match a specialized category."

    # Ambiguous / insufficient information
    ambiguous_phrases = [
        "something is wrong",
        "not working properly",
        "please fix it",
        "it is not working",
        "doesn't work",
        "does not work"
    ]

    if any(phrase in text for phrase in ambiguous_phrases):
        category = "General Support"
        urgency = "Medium"
        confidence = 0.50
        reason = "The ticket does not provide enough information to identify the issue."

        assigned_team, human_review = route_ticket(
            category,
            confidence
        )

        return ClassificationResult(
            category=category,
            urgency=urgency,
            confidence=confidence,
            assigned_team=assigned_team,
            human_review=human_review,
            reason=reason
        )

    # Security
    if any(word in text for word in [
        "hacked",
        "fraud",
        "unauthorized",
        "suspicious login",
        "security breach",
        "stolen"
    ]):
        category = "Security"
        confidence = 0.95
        urgency = "Critical"
        reason = "The ticket contains security-related indicators."

    # Account & Login
    elif any(word in text for word in [
        "login",
        "log in",
        "password",
        "sign in",
        "account access",
        "locked account"
    ]):
        category = "Account & Login"
        confidence = 0.90
        urgency = "High"
        reason = "The ticket concerns account access or authentication."

    # Billing & Payments
    elif any(word in text for word in [
        "payment",
        "billing",
        "invoice",
        "charged",
        "refund",
        "subscription"
    ]):
        category = "Billing & Payments"
        confidence = 0.90
        urgency = "Medium"
        reason = "The ticket concerns billing or payment."

        if "charged twice" in text:
            urgency = "High"

    # Technical Issue
    elif any(word in text for word in [
        "error",
        "crash",
        "bug",
        "not working",
        "server",
        "application failed"
    ]):
        category = "Technical Issue"
        confidence = 0.85
        urgency = "Medium"
        reason = "The ticket contains technical problem indicators."

        # High urgency technical issues
        if any(word in text for word in [
            "server down",
            "server is down",
            "system down",
            "system is down",
            "crash"
        ]):
            urgency = "High"

    # Product / Feature Request
    elif any(word in text for word in [
        "feature",
        "request",
        "suggestion",
        "would like",
        "could you add"
    ]):
        category = "Product/Feature Request"
        confidence = 0.85
        urgency = "Low"
        reason = "The customer appears to be requesting a product feature."

    # Decide routing
    assigned_team, human_review = route_ticket(
        category,
        confidence
    )

    return ClassificationResult(
        category=category,
        urgency=urgency,
        confidence=confidence,
        assigned_team=assigned_team,
        human_review=human_review,
        reason=reason
    )