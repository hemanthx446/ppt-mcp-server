# Principle 08: Murphy's Law

- **ID:** `08_murphys_law`
- **Tier:** Contextual (Selected by Problem, Audience & Decision)
- **Category:** Failure-Mode & Resilience Planning

## 1. Definition and Intended Meaning
Anything that can go wrong in production—network dropouts, third-party API delays, user errors, or cutover rollbacks—will eventually happen under peak load.

## 2. When to Apply It
- Mission-critical operations, field/plant connectivity, security/compliance gates, go-live cutovers, and risk mitigation slides.

## 3. When Not to Apply It
- High-level visioning decks where technical failure modes are out of scope.

## 4. Questions the Reasoning Engine Should Ask
1. What happens when the network drops, the external portal times out, or an audit slips?
2. Does the proposal include concrete fallback, retry, and rollback mechanisms?

## 5. Expected Impact on Presentation Decisions
- Strengthens risk matrices, offline/retry architectures, DR/RTO/RPO commitments, and pre-go-live quality gates.

## 6. Limitations and Potential Misuse
- Excessive focus on worst-case edge cases can bloat scope and cost (potential conflict with **Principle 03: Law of Diminishing Returns** and **Principle 10: Occam's Razor**).

## 7. Decision Influence Record Template
- **Status:** `applied` or `skipped`
- **Decision Changed / No Change:** Record failure modes and mitigations added.
