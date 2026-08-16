# Decision Boundary

## Overview

The support ticket agent classifies incoming tickets by category and urgency, assigns a confidence score, and routes the ticket to the appropriate team.

The system uses a deterministic rule-based classification approach with a confidence-based human-review boundary.

## Supported Categories

The agent currently supports:

- Account & Login
- Security
- Billing & Payments
- Technical Issue
- Product/Feature Request
- General Support

## Confidence Boundary

The confidence score represents an operational confidence score used for routing decisions. It is not a statistically calibrated probability.

The routing boundary is:

| Confidence | Decision |
|------------|----------|
| >= 0.60 | Automatic team routing |
| < 0.60 | Human review |

For example:

```text
Confidence = 0.90
→ Automatically routed

Confidence = 0.85
→ Automatically routed

Confidence = 0.50
→ Human Review