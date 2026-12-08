"""
Governed Presentation Pipeline Support:
- B. Native PowerPoint Editability Verification
- C. Slide-Level Traceability Record (brief -> storyline -> evidence & claim types)
- D. Reproducibility Generation Record (inputs, versions, skills, principles, timestamps)
"""

import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


SERVER_VERSION = "1.4.0-governed"
KNOWLEDGE_LAYER_VERSION = "1.0.0"


def _get_git_metadata() -> Dict[str, str]:
    """Read current Git branch and commit SHA safely without mutating repository."""
    meta = {"git_branch": "unknown", "git_commit": "unknown"}
    try:
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        commit = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        meta["git_branch"] = branch
        meta["git_commit"] = commit
    except Exception:
        pass
    return meta


def verify_native_editability(pptx_path: str) -> Dict[str, Any]:
    """
    Requirement B: Verify that generated PowerPoint objects remain native editable
    PowerPoint objects (text frames, tables, charts, shapes/connectors) rather than
    flattened full-slide screenshots.
    """
    pptx_path = os.path.abspath(pptx_path)
    if not os.path.exists(pptx_path):
        return {"status": "FAIL", "error": f"File not found: {pptx_path}", "slides": []}

    prs = Presentation(pptx_path)
    slide_w = prs.slide_width or 1
    slide_h = prs.slide_height or 1
    slide_area = float(slide_w * slide_h)

    totals = {
        "editable_text_boxes": 0,
        "native_tables": 0,
        "native_charts": 0,
        "editable_shapes_and_connectors": 0,
        "pictures": 0,
        "flattened_slide_violations": 0,
    }
    slide_reports: List[Dict[str, Any]] = []

    for idx, slide in enumerate(prs.slides, 1):
        counts = {
            "editable_text_boxes": 0,
            "native_tables": 0,
            "native_charts": 0,
            "editable_shapes_and_connectors": 0,
            "pictures": 0,
        }
        large_picture_area_ratio = 0.0

        for shp in slide.shapes:
            if shp.has_table:
                counts["native_tables"] += 1
            if shp.has_chart:
                counts["native_charts"] += 1
            if shp.has_text_frame and shp.text_frame.text.strip():
                counts["editable_text_boxes"] += 1

            stype = getattr(shp, "shape_type", None)
            if stype == MSO_SHAPE_TYPE.PICTURE:
                counts["pictures"] += 1
                area_ratio = float(shp.width * shp.height) / slide_area
                if area_ratio > large_picture_area_ratio:
                    large_picture_area_ratio = area_ratio
            elif stype in (
                MSO_SHAPE_TYPE.AUTO_SHAPE,
                MSO_SHAPE_TYPE.LINE,
                MSO_SHAPE_TYPE.FREEFORM,
                MSO_SHAPE_TYPE.GROUP,
            ):
                counts["editable_shapes_and_connectors"] += 1

        # Flag as flattened screenshot if a picture covers > 70% of canvas and there are 0 editable text/tables/charts
        is_flattened = (
            large_picture_area_ratio > 0.70
            and counts["editable_text_boxes"] == 0
            and counts["native_tables"] == 0
            and counts["native_charts"] == 0
        )
        if is_flattened:
            totals["flattened_slide_violations"] += 1

        for k in ("editable_text_boxes", "native_tables", "native_charts", "editable_shapes_and_connectors", "pictures"):
            totals[k] += counts[k]

        slide_reports.append({
            "slide_number": idx,
            **counts,
            "max_picture_area_ratio": round(large_picture_area_ratio, 3),
            "flattened_violation": is_flattened,
        })

    return {
        "status": "PASS" if totals["flattened_slide_violations"] == 0 else "FAIL",
        "total_slides": len(prs.slides),
        "totals": totals,
        "slides": slide_reports,
        "limitations": [
            "PowerPoint COM PNG export produces raster images strictly for external visual review; the .pptx itself retains native objects."
        ],
    }


def build_traceability_record(
    brief: str,
    research_data: Dict[str, Any],
    storyline: Dict[str, Any],
    principles_report: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Requirement C: Build slide-level traceability linking brief -> storyline ->
    source evidence and distinguishing facts, assumptions, estimates, and recommendations.
    Stored internally; never printed on client-facing slides.
    """
    slides_trace: List[Dict[str, Any]] = []
    explicit_assumptions = set(research_data.get("assumptions", []))
    explicit_estimates = set(research_data.get("estimates", []))
    unverified = set(research_data.get("unverified_claims", []))

    for s in storyline.get("slides", []):
        evidence_keys = s.get("evidence_keys", [])
        claims: List[Dict[str, str]] = []
        for key in evidence_keys:
            if key in research_data:
                classification = "fact"
                if key in explicit_assumptions or "assumption" in key.lower():
                    classification = "assumption"
                elif key in explicit_estimates or "cost" in key.lower() or "budget" in key.lower():
                    classification = "estimate"
                elif "recommend" in key.lower() or "roadmap" in key.lower():
                    classification = "recommendation"
                claims.append({
                    "evidence_key": key,
                    "classification": classification,
                    "verified_in_input": True,
                })
            else:
                claims.append({
                    "evidence_key": key,
                    "classification": "unverified",
                    "verified_in_input": False,
                })

        for u in unverified:
            if s.get("role") in ("risks", "assumptions", "executive_summary"):
                claims.append({
                    "evidence_key": u,
                    "classification": "unverified",
                    "verified_in_input": False,
                })

        slides_trace.append({
            "slide_number": s.get("slide_number"),
            "role": s.get("role", "content"),
            "narrative_objective": s.get("message", ""),
            "action_title": s.get("action_title", s.get("title", "")),
            "content_shape": s.get("content_shape", ""),
            "evidence_keys": evidence_keys,
            "claim_audit": claims,
        })

    return {
        "brief_summary": brief.strip()[:500],
        "client_name": research_data.get("client_name", "Enterprise Client"),
        "slide_count": len(slides_trace),
        "slides": slides_trace,
        "principles_applied": principles_report.get("mandatory_applied", []) + principles_report.get("contextual_selected", []),
        "principle_conflicts": principles_report.get("conflicts_surfaced", []),
    }


def build_generation_record(
    *,
    brief: str,
    research_data: Dict[str, Any],
    output_path: str,
    theme: str,
    audience: str,
    decision: str,
    selected_skills: List[str],
    principles_report: Dict[str, Any],
    traceability: Dict[str, Any],
    editability: Dict[str, Any],
    qa_report: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Requirement D: Build an auditable reproducibility record capturing inputs,
    input hash, versions, configuration, timestamps, and non-determinism notes.
    """
    canonical_input = json.dumps(
        {"brief": brief, "research_data": research_data, "theme": theme, "audience": audience, "decision": decision},
        sort_keys=True,
        ensure_ascii=False,
    )
    input_sha256 = hashlib.sha256(canonical_input.encode("utf-8")).hexdigest()
    git_meta = _get_git_metadata()

    return {
        "schema_version": "1.0.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "output_pptx": os.path.abspath(output_path),
        "versions": {
            "server_version": SERVER_VERSION,
            "knowledge_layer_version": KNOWLEDGE_LAYER_VERSION,
            **git_meta,
        },
        "inputs": {
            "brief": brief,
            "audience": audience,
            "decision": decision,
            "theme": theme,
            "input_sha256": input_sha256,
            "research_data_keys": sorted(list(research_data.keys())),
        },
        "governance": {
            "selected_skills": selected_skills,
            "principles_applied": principles_report.get("mandatory_applied", []) + principles_report.get("contextual_selected", []),
            "principle_decision_log": principles_report.get("decision_log", []),
            "principle_conflicts": principles_report.get("conflicts_surfaced", []),
        },
        "traceability": traceability,
        "native_editability": editability,
        "qa_outcome": {
            "status": qa_report.get("status", "UNKNOWN"),
            "blocking_count": qa_report.get("blocking_count", 0),
            "warning_count": qa_report.get("warning_count", 0),
        },
        "non_determinism_notes": [
            "Deck generation from identical brief, research_data, and theme is deterministic for XML structure and slide specs.",
            "External PowerPoint COM PNG/PDF rendering (when enabled) depends on local Microsoft PowerPoint font metrics.",
        ],
    }


def save_governance_record(output_pptx_path: str, record: Dict[str, Any]) -> str:
    """Persist internal governance, traceability, and reproducibility record beside the deck."""
    gov_path = os.path.splitext(os.path.abspath(output_pptx_path))[0] + ".governance.json"
    with open(gov_path, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)
    return gov_path
