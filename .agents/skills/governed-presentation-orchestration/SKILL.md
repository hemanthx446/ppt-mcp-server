---
name: governed-presentation-orchestration
description: Orchestrates the single governed presentation-generation journey (Brief -> Audience & Decision -> Storyline -> Visual Choice -> Build -> Render -> Review -> Delivery), integrating the 10 Enterprise Thinking Principles with existing Lumbini, storytelling, SAP, transformation, and UX skills.
---

# Governed Presentation Orchestration Skill

## 1. Single Governed Journey
Every presentation follows one auditable end-to-end journey:

`Brief` ➔ `Audience & Decision` ➔ `Storyline` ➔ `Visual Choice` ➔ `Build` ➔ `Render` ➔ `Review` ➔ `Delivery`

## 2. Integrating Enterprise Thinking Principles (`knowledge/principles/`)
- **Mandatory Operating Disciplines (Always Applied):**
  1. **Parkinson's Law (`01_parkinsons_law`)**: Enforce slide-count, speaking-time, and word-budget caps.
  2. **Chesterton's Fence (`02_chestertons_fence`)**: Document and preserve valid legacy systems, controls, and dependencies before proposing change.
  3. **Law of Diminishing Returns (`03_law_of_diminishing_returns`)**: Cap detail and KPI density at the decision-useful threshold.
- **Contextual Principles (Selected by Problem, Audience & Decision):**
  4. **Pareto Principle (`04_pareto_principle`)**: Lead with the vital-few workflows driving 80% of value or risk.
  5. **Butterfly Effect (`05_butterfly_effect`)**: Surface upstream/downstream ripple risks in coupled ERP/MES architectures.
  6. **Unquestioned Assumption Check (`06_unquestioned_assumption_check`)**: Separate facts, assumptions, estimates, and unverified claims.
  7. **Lindy Effect (`07_lindy_effect`)**: Anchor architecture choices on proven standards (e.g., ISA-95, clean-core SAP APIs).
  8. **Murphy's Law (`08_murphys_law`)**: Stress-test failure modes, offline queues, and rollback controls.
  9. **Dunning-Kruger Effect (`09_dunning_kruger_effect`)**: Calibrate readiness baselines, training, and hypercare buffers.
  10. **Occam's Razor (`10_occams_razor`)**: Prefer fewer moving parts and cleaner narratives when requirements are met.

## 3. Governance & Non-Exposure Rules
- **Record Every Decision:** Log whether each applied principle changed a decision or produced `No change`.
- **Surface Conflicts:** If two principles conflict (e.g., *Occam's Razor* vs *Butterfly Effect / Murphy's Law*), record the tension and resolution explicitly in `.governance.json`.
- **Client-Facing Purity:** Never print internal principle names or engineering metadata on client-facing slides unless explicitly requested.

## 4. Three Quality Levels
1. **Automated Validation:** `tools/qa_pptx.py`, `QualityGate.audit_deck`, `verify_native_editability`, and `check_principle_name_leakage`.
2. **Visual Review:** Rendered 1080p PNG inspection of every slide.
3. **Human Verdict:** Final sign-off on business logic, evidence, assumptions, and decision relevance.
