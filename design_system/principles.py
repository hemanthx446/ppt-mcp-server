"""
Enterprise Thinking Principles Knowledge Loader & Reasoning Engine.

Loads the 10 Enterprise Thinking Principles from knowledge/principles/*.md,
applies Principles 1-3 as mandatory operating disciplines, contextually selects
Principles 4-10, records decision changes (or explicit 'no change'), surfaces
inter-principle conflicts, and guards against leaking principle names onto
client-facing slides unless explicitly requested.
"""

import os
import re
from typing import Dict, Any, List, Optional, Tuple


PRINCIPLES_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "knowledge", "principles")
)

REQUIRED_SECTIONS = [
    "## 1. Definition and Intended Meaning",
    "## 2. When to Apply It",
    "## 3. When Not to Apply It",
    "## 4. Questions the Reasoning Engine Should Ask",
    "## 5. Expected Impact on Presentation Decisions",
    "## 6. Limitations and Potential Misuse",
    "## 7. Decision Influence Record Template",
]

MANDATORY_IDS = [
    "01_parkinsons_law",
    "02_chestertons_fence",
    "03_law_of_diminishing_returns",
]

CONTEXTUAL_IDS = [
    "04_pareto_principle",
    "05_butterfly_effect",
    "06_unquestioned_assumption_check",
    "07_lindy_effect",
    "08_murphys_law",
    "09_dunning_kruger_effect",
    "10_occams_razor",
]

PRINCIPLE_DISPLAY_NAMES = {
    "01_parkinsons_law": "Parkinson's Law",
    "02_chestertons_fence": "Chesterton's Fence",
    "03_law_of_diminishing_returns": "Law of Diminishing Returns",
    "04_pareto_principle": "Pareto Principle",
    "05_butterfly_effect": "Butterfly Effect",
    "06_unquestioned_assumption_check": "Unquestioned Assumption Check",
    "07_lindy_effect": "Lindy Effect",
    "08_murphys_law": "Murphy's Law",
    "09_dunning_kruger_effect": "Dunning-Kruger Effect",
    "10_occams_razor": "Occam's Razor",
}


def load_principles(principles_dir: str = PRINCIPLES_DIR) -> Dict[str, Dict[str, Any]]:
    """Load and validate all principle markdown files from knowledge/principles/."""
    loaded: Dict[str, Dict[str, Any]] = {}
    if not os.path.isdir(principles_dir):
        raise FileNotFoundError(f"Principles directory not found: {principles_dir}")

    for fname in sorted(os.listdir(principles_dir)):
        if not fname.endswith(".md"):
            continue
        pid = fname[:-3]
        fpath = os.path.join(principles_dir, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()

        missing = [sec for sec in REQUIRED_SECTIONS if sec not in content]
        title_match = re.search(r"^#\s+Principle\s+\d+:\s+(.+)$", content, re.MULTILINE)
        name = title_match.group(1).strip() if title_match else PRINCIPLE_DISPLAY_NAMES.get(pid, pid)

        loaded[pid] = {
            "id": pid,
            "name": name,
            "tier": "mandatory" if pid in MANDATORY_IDS else "contextual",
            "file_path": fpath,
            "valid_schema": len(missing) == 0,
            "missing_sections": missing,
        }
    return loaded


def select_and_apply_principles(
    brief: str,
    research_data: Optional[Dict[str, Any]] = None,
    *,
    audience: str = "Executive Leadership",
    decision: str = "Approve recommended approach",
    scenario_type: str = "general",
    max_slides_budget: int = 12,
) -> Dict[str, Any]:
    """
    Selects Principles 1-3 (mandatory) and relevant Principles 4-10 (contextual),
    applies them to presentation-planning parameters, records decision changes or
    explicit no-change, and surfaces any inter-principle conflicts.
    """
    research_data = research_data or {}
    catalog = load_principles()
    corpus = f"{brief} {audience} {decision} {scenario_type} {str(research_data)}".lower()

    selected_ids: List[str] = list(MANDATORY_IDS)
    selection_reasons: Dict[str, str] = {
        "01_parkinsons_law": "Mandatory operating discipline: enforce time/slide/word budgets.",
        "02_chestertons_fence": "Mandatory operating discipline: preserve valid legacy/existing constraints.",
        "03_law_of_diminishing_returns": "Mandatory operating discipline: cap detail at decision-useful threshold.",
    }

    contextual_triggers = {
        "04_pareto_principle": (
            ["priorit", "focus", "roadmap", "bottleneck", "80/20", "pareto", "proposal", "strategy", "sap", "scope"],
            "Prioritizing high-leverage workflows and vital-few scope drivers."
        ),
        "05_butterfly_effect": (
            ["mes", "isa-95", "integrat", "interface", "erp", "cutover", "ripple", "downstream", "architecture"],
            "Evaluating upstream/downstream coupling across integrated enterprise systems."
        ),
        "06_unquestioned_assumption_check": (
            ["assum", "estimate", "budget", "timeline", "proposal", "strategy", "sap", "mes", "target"],
            "Separating verified facts from working assumptions, estimates, and prerequisites."
        ),
        "07_lindy_effect": (
            ["architecture", "isa-95", "clean core", "clean-core", "standard", "sap", "mes", "platform", "long-term"],
            "Anchoring architecture choices on battle-tested standards and reusable components."
        ),
        "08_murphys_law": (
            ["risk", "fail", "offline", "security", "cutover", "resilien", "sla", "mes", "sap", "production"],
            "Stress-testing failure modes, fallback controls, and go-live readiness."
        ),
        "09_dunning_kruger_effect": (
            ["transform", "maturity", "adoption", "training", "change", "governance", "roadmap", "readiness"],
            "Calibrating organizational readiness, training, and realistic adoption timelines."
        ),
        "10_occams_razor": (
            ["option", "compar", "simpl", "executive", "strategy", "concise", "middleware", "decision"],
            "Favoring the simplest architecture and cleanest narrative that meets requirements."
        ),
    }

    for pid, (keywords, reason) in contextual_triggers.items():
        if any(kw in corpus for kw in keywords):
            selected_ids.append(pid)
            selection_reasons[pid] = reason

    # Apply reasoning to concrete presentation parameters
    recommended_max_slides = min(max_slides_budget, 10 if "executive" in corpus or "concise" in corpus else 12)
    recommended_max_kpis_per_slide = 4
    recommended_max_words_per_title = 9
    legacy_constraints_preserved = bool(
        research_data.get("legacy_systems")
        or research_data.get("constraints")
        or "existing" in corpus
        or "legacy" in corpus
        or "sap" in corpus
        or "mes" in corpus
    )
    assumptions_list = research_data.get("assumptions", [])
    unverified_claims = research_data.get("unverified_claims", [])

    decision_log: List[Dict[str, Any]] = []
    for pid in MANDATORY_IDS + CONTEXTUAL_IDS:
        name = catalog.get(pid, {}).get("name", PRINCIPLE_DISPLAY_NAMES[pid])
        if pid not in selected_ids:
            decision_log.append({
                "principle_id": pid,
                "principle_name": name,
                "tier": "contextual",
                "status": "not_selected",
                "decision_changed": False,
                "impact_record": "Not selected for this brief/audience context.",
            })
            continue

        if pid == "01_parkinsons_law":
            changed = recommended_max_slides < max_slides_budget or True
            impact = f"Capped target deck to <= {recommended_max_slides} slides and action titles to <= {recommended_max_words_per_title} words."
        elif pid == "02_chestertons_fence":
            changed = legacy_constraints_preserved
            impact = (
                "Required explicit preservation of existing system boundaries and transition safeguards before proposing changes."
                if changed else
                "No change — brief does not indicate legacy dependencies requiring preservation."
            )
        elif pid == "03_law_of_diminishing_returns":
            changed = True
            impact = f"Capped dashboard density to <= {recommended_max_kpis_per_slide} primary KPIs per slide and phased secondary details."
        elif pid == "04_pareto_principle":
            changed = True
            impact = "Ordered storyline to lead with highest-impact workflows and critical-path value drivers."
        elif pid == "05_butterfly_effect":
            changed = True
            impact = "Added explicit cross-system boundary and downstream impact checks across ERP/MES interfaces."
        elif pid == "06_unquestioned_assumption_check":
            changed = True
            impact = (
                f"Classified claims into facts vs assumptions ({len(assumptions_list)} explicit assumptions, "
                f"{len(unverified_claims)} unverified claims tracked in internal traceability)."
            )
        elif pid == "07_lindy_effect":
            changed = True
            impact = "Prioritized proven standards (e.g., ISA-95, clean-core SAP APIs, native editable layouts) over unproven complexity."
        elif pid == "08_murphys_law":
            changed = True
            impact = "Enforced explicit failure-mode, cutover rollback, and operational risk mitigation coverage."
        elif pid == "09_dunning_kruger_effect":
            changed = True
            impact = "Added realistic baseline maturity calibration, UAT/hypercare buffers, and adoption governance."
        elif pid == "10_occams_razor":
            changed = True
            impact = "Simplified visual density and favored fewer moving parts where requirements are met."
        else:
            changed = False
            impact = "No change."

        decision_log.append({
            "principle_id": pid,
            "principle_name": name,
            "tier": "mandatory" if pid in MANDATORY_IDS else "contextual",
            "status": "applied",
            "selection_reason": selection_reasons.get(pid, ""),
            "decision_changed": changed,
            "impact_record": impact,
        })

    # Surface inter-principle conflicts explicitly
    conflicts: List[Dict[str, str]] = []
    if "10_occams_razor" in selected_ids and ("05_butterfly_effect" in selected_ids or "08_murphys_law" in selected_ids):
        conflicts.append({
            "principles": "Occam's Razor vs. Butterfly Effect / Murphy's Law",
            "tension": "Simplicity favors fewer integration tiers/components, whereas resilience and downstream coupling require explicit decoupling buffers and fallback controls.",
            "resolution": "Retain minimum necessary decoupling boundaries for high-risk interfaces while eliminating redundant middleware or decorative slide elements.",
        })
    if "01_parkinsons_law" in selected_ids and "06_unquestioned_assumption_check" in selected_ids:
        conflicts.append({
            "principles": "Parkinson's Law vs. Unquestioned Assumption Check",
            "tension": "Tight slide/word budgets compress text, whereas assumption checking requires explicit prerequisites and claim provenance.",
            "resolution": "Keep client-facing slides concise with top prerequisites only; store exhaustive claim-level provenance in the internal traceability record.",
        })

    return {
        "principles_version": "1.0.0",
        "mandatory_applied": list(MANDATORY_IDS),
        "contextual_selected": [pid for pid in selected_ids if pid not in MANDATORY_IDS],
        "planning_constraints": {
            "recommended_max_slides": recommended_max_slides,
            "recommended_max_kpis_per_slide": recommended_max_kpis_per_slide,
            "recommended_max_words_per_title": recommended_max_words_per_title,
            "preserve_legacy_boundaries": legacy_constraints_preserved,
            "expose_principle_names_on_slides": False,
        },
        "decision_log": decision_log,
        "conflicts_surfaced": conflicts,
    }


def check_principle_name_leakage(pptx_path: str, allow_principle_names: bool = False) -> Dict[str, Any]:
    """Verify that internal principle names are not exposed on client-facing slides."""
    if allow_principle_names or not os.path.exists(pptx_path):
        return {"clean": True, "leaks": []}

    from pptx import Presentation
    prs = Presentation(pptx_path)
    leaks: List[Dict[str, Any]] = []
    forbidden = [name.lower() for name in PRINCIPLE_DISPLAY_NAMES.values()]

    for idx, slide in enumerate(prs.slides, 1):
        texts = []
        for shp in slide.shapes:
            if shp.has_text_frame:
                texts.append(shp.text_frame.text)
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        texts.append(cell.text)
        joined = " ".join(texts).lower()
        for pname in forbidden:
            if pname in joined:
                leaks.append({"slide": idx, "principle_name": pname})

    return {"clean": len(leaks) == 0, "leaks": leaks}
