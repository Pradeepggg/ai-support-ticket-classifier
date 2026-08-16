# AI Support Ticket Classifier & Router

An AI-agent-style support ticket classification and routing system built with Python and FastAPI.

The system accepts customer support tickets containing a subject and body, classifies the ticket category and urgency, assigns a confidence score, routes the ticket to the appropriate team, and sends uncertain tickets for human review.

---

## Features

- Single support ticket classification
- Batch ticket processing
- Category classification
- Urgency classification
- Confidence scoring
- Automatic team routing
- Human-review escalation for uncertain tickets
- Sample ticket dataset
- Automatic classified output generation
- Automated tests
- Evaluation metrics
- Swagger API documentation

---

## Supported Categories

The classifier supports the following categories:

- Account & Login
- Security
- Billing & Payments
- Technical Issue
- Product/Feature Request
- General Support

---

## Routing Teams

| Category | Assigned Team |
|---|---|
| Account & Login | Account Support |
| Security | Security Team |
| Billing & Payments | Billing Team |
| Technical Issue | Technical Support |
| Product/Feature Request | Product Team |
| General Support | Human Review |

---

## Decision Boundary

The system uses a confidence-based routing boundary.

| Confidence | Action |
|---|---|
| >= 0.60 | Automatic team routing |
| < 0.60 | Human review |

Examples:

- Confidence = 0.90 → Automatic routing
- Confidence = 0.85 → Automatic routing
- Confidence = 0.50 → Human Review

The confidence value is an operational routing score and should not be interpreted as a statistically calibrated probability.

Ambiguous tickets are intentionally assigned lower confidence so that the system prefers human review rather than making an unreliable routing decision.

More details are available in `decision_boundary.md`.

---

## Architecture

```text
                    Support Ticket
                          |
                          v
                    FastAPI API
                          |
                          v
                  Ticket Classifier
                          |
             +------------+------------+
             |            |            |
             v            v            v
          Category      Urgency     Confidence
             |            |            |
             +------------+------------+
                          |
                          v
                        Router
                          |
              +-----------+-----------+
              |                       |
              v                       v
        Team Assignment         Human Review