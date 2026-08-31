# DecisionReplay

## Overview

DecisionReplay is a decision-review system that records how a decision was made and later compares the expected outcome with what actually happened.

The key idea is:

> Review a decision using the information that was available when the decision was made, rather than judging it only from information that became available later.

DecisionReplay preserves:

- Decision context
- Decision maker
- Chosen option
- Information available at decision time
- Original reasoning
- Expected outcomes
- Actual outcomes
- Differences between expectations and reality
- Lessons learned

---

# Problem Statement

After an outcome is known, it is easy to say:

> "We should have known this would happen."

However, the person making the decision may not have had that information at the time.

For example:

```text
Decision Time

Supplier A:
Cost: ₹80,000
Delivery estimate: 5 days
Reliability: 90%

Decision:
Choose Supplier A
