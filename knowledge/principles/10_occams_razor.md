# Principle 10: Occam's Razor

- **ID:** `10_occams_razor`
- **Tier:** Contextual (Selected by Problem, Audience & Decision)
- **Category:** Architectural & Narrative Simplicity

## 1. Definition and Intended Meaning
Among competing solutions or explanations that satisfy the same requirements, prefer the one with the fewest moving parts, fewest middleware hops, and clearest narrative.

## 2. When to Apply It
- Architecture option comparisons, executive decision decks, and visual layout selection where unnecessary complexity obscures the choice.

## 3. When Not to Apply It
- Do not oversimplify when regulatory separation, security isolation, or high-availability decoupling genuinely requires an extra tier.

## 4. Questions the Reasoning Engine Should Ask
1. Can we achieve the same business outcome with fewer middleware layers, fewer slides, or fewer visual elements?
2. Is every component in this architecture diagram strictly necessary for the stated requirement?

## 5. Expected Impact on Presentation Decisions
- Favors direct integration options when middleware is unnecessary, removes decorative slide clutter, and sharpens executive recommendations.

## 6. Limitations and Potential Misuse
- Naive simplicity can strip out essential resilience or ripple-effect safeguards (surface any conflict with **Principle 05: Butterfly Effect** or **Principle 08: Murphy's Law**).

## 7. Decision Influence Record Template
- **Status:** `applied` or `skipped`
- **Decision Changed / No Change:** Record simplifications made or conflicts surfaced.
