# Principle 05: Butterfly Effect

- **ID:** `05_butterfly_effect`
- **Tier:** Contextual (Selected by Problem, Audience & Decision)
- **Category:** Systems Coupling & Downstream Impact

## 1. Definition and Intended Meaning
Small upstream changes in master data, interfaces, or operational rules can trigger disproportionate downstream disruptions across connected enterprise systems.

## 2. When to Apply It
- Complex ERP/MES integration architectures, cutover planning, master-data governance, and multi-plant transformations.

## 3. When Not to Apply It
- Simple, isolated single-system proposals where downstream coupling is minimal.

## 4. Questions the Reasoning Engine Should Ask
1. If this upstream interface, data field, or timing assumption shifts slightly, what breaks downstream in finance, shop-floor execution, or reporting?
2. Are decoupling buffers, queues, or fallback controls shown in the architecture?

## 5. Expected Impact on Presentation Decisions
- Highlights integration boundaries, asynchronous decoupling, and cross-functional risk mitigations in architecture and cutover slides.

## 6. Limitations and Potential Misuse
- Can create alarmism or over-engineered architectures when simple direct controls suffice (potential conflict with **Principle 10: Occam's Razor**).

## 7. Decision Influence Record Template
- **Status:** `applied` or `skipped`
- **Decision Changed / No Change:** Record downstream ripple risks surfaced, or conflict with Occam's Razor.
