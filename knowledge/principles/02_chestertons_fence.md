# Principle 02: Chesterton's Fence

- **ID:** `02_chestertons_fence`
- **Tier:** Mandatory Operating Discipline (Always Applied)
- **Category:** Architectural Preservation & Change Governance

## 1. Definition and Intended Meaning
Do not remove, replace, or redesign an existing process, system, or control until you understand why it was put there in the first place.

## 2. When to Apply It
- **Always** before recommending removal or replacement of legacy ERP/MES workflows, interfaces, governance controls, or existing presentation/repository components.

## 3. When Not to Apply It
- Do not use it as an excuse to preserve genuinely obsolete, broken, or duplicate manual workarounds once their original rationale has been verified as no longer valid.

## 4. Questions the Reasoning Engine Should Ask
1. Why does the current system, process, or control exist today?
2. What downstream dependencies, regulatory rules, or operational safeguards rely on it?
3. Have we documented what breaks if this component is removed or bypassed?

## 5. Expected Impact on Presentation Decisions
- Ensures transformation roadmaps and architecture slides explicitly acknowledge legacy constraints, integration dependencies, and transition safeguards rather than proposing naive "rip-and-replace" slides.

## 6. Limitations and Potential Misuse
- Can create status-quo bias if invoked without testing whether the original constraint still holds.

## 7. Decision Influence Record Template
- **Status:** `applied`
- **Decision Changed / No Change:** Record preserved legacy dependencies/safeguards or `No change — greenfield scope with no legacy fence`.
