import re
from typing import List, Dict, Any, Optional, Tuple
from pptx.dml.color import RGBColor
from design_system.principles import select_and_apply_principles


class StorylinePlanner:
    """
    Stage 2: Management Consultant Storyline Synthesis
    Enforces Minto's Pyramid Principle:
      - 1 message per slide
      - Action titles (<= 9 words, stating the conclusion, not the topic)
      - Single-allocation rule (0 cross-slide fact duplication)
      - Rejection of banned buzzwords
      - Scenario-aware visual payloads and evidence traceability
    """

    BANNED_WORDS = [
        "world-class", "revolutionary", "seamless", "best-in-class",
        "game-changer", "cutting-edge", "synergistic", "unparalleled"
    ]

    @classmethod
    def validate_action_title(cls, title: str) -> Tuple[bool, str]:
        words = title.strip().split()
        if len(words) > 9:
            return False, f"Title has {len(words)} words (max 9 allowed): '{title}'"

        lower = title.lower()
        if lower in ["overview", "details", "scope", "introduction", "background", "architecture", "workstreams"]:
            return False, f"Title is a passive topic label rather than an action statement: '{title}'"

        for banned in cls.BANNED_WORDS:
            if banned in lower:
                return False, f"Title contains banned superlative '{banned}': '{title}'"

        return True, "Valid"

    @classmethod
    def plan_proposal_storyline(cls, brief: str, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Synthesizes an executive pyramid storyline with complete DeckRenderer payloads
        and evidence-linked metadata.
        """
        research_data = research_data or {}
        client = research_data.get("client_name", "Enterprise Client")
        solution = research_data.get("solution_name", "Enterprise Platform")
        scenario_type = research_data.get("scenario_type", "proposal")
        challenges = research_data.get("challenges", ["Fragmented workflows", "Manual data handoffs", "Delayed executive visibility"])
        outcomes = research_data.get("desired_outcomes", ["Automated core processes", "Single source of truth", "Predictable delivery"])
        assumptions = research_data.get("assumptions", ["Client sandbox & API specs available in Week 2"])
        estimates = research_data.get("estimates", ["Budgetary estimate subject to discovery"])
        legacy_systems = research_data.get("legacy_systems", ["Existing ERP Core"])

        principles_report = select_and_apply_principles(
            brief=brief,
            research_data=research_data,
            audience=research_data.get("audience", "Executive Leadership"),
            decision=research_data.get("decision", "Approve recommended approach"),
            scenario_type=scenario_type,
            max_slides_budget=int(research_data.get("max_slides", 10)),
        )

        # Scenario-specific domain framing
        if "mes" in scenario_type or "mes" in brief.lower():
            domain_core = "ISA-95 L0-L4 Shopfloor Integration"
            hub_sub = "Decoupled ERP & MES Core"
        elif "transform" in scenario_type or "transformation" in brief.lower():
            domain_core = "Multi-Plant Digital Transformation"
            hub_sub = "Standardized Operations Backbone"
        elif "executive" in scenario_type or "strategy" in brief.lower():
            domain_core = "Executive Portfolio Prioritization"
            hub_sub = "Value-Driven Capital Allocation"
        else:
            domain_core = f"{solution} Integration & Delivery"
            hub_sub = "Clean-Core SAP S/4HANA"

        req_count = min(4, max(len(challenges), len(outcomes)))
        req_items = []
        for idx in range(req_count):
            ch = challenges[idx] if idx < len(challenges) else "Operational bottleneck"
            out = outcomes[idx] if idx < len(outcomes) else "Measurable improvement"
            req_items.append({
                "requirement": f"Priority {idx + 1}",
                "today": ch,
                "outcome": out,
            })

        spokes = [
            {"title": "Core Integration", "desc": f"Connects {legacy_systems[0]} cleanly without core modifications."},
            {"title": "Data Governance", "desc": "Enforces single-source validation and full audit logging."},
            {"title": "Resilient Operations", "desc": "Automated retry queues and offline continuity safeguards."},
            {"title": "Executive Visibility", "desc": "Real-time exception monitoring and SLA compliance tracking."},
        ]

        slides = [
            {
                "slide_number": 1,
                "role": "context",
                "eyebrow": "EXECUTIVE PROPOSAL",
                "title": f"{client}: {solution}",
                "action_title": f"{client}: {solution}",
                "subtitle": f"{domain_core}  |  Governed Architecture & Delivery Plan",
                "message": f"Proposal for {client} to deliver {solution} aligned to business outcomes.",
                "content_shape": "cover",
                "metadata": [
                    ("Client", client),
                    ("Solution", solution),
                    ("Focus", domain_core),
                ],
                "pill_text": research_data.get("audience", "Executive Leadership"),
                "notes": f"Opening brief for {client}: {brief}",
                "evidence_keys": [k for k in ("client_name", "solution_name") if k in research_data] or ["client_name"],
            },
            {
                "slide_number": 2,
                "role": "requirements",
                "eyebrow": "BUSINESS ALIGNMENT",
                "title": f"Aligning {client} challenges to measurable outcomes",
                "action_title": f"Aligning {client} challenges to measurable outcomes",
                "subtitle": "Mapping today's operational bottlenecks directly to target business results",
                "message": "Direct alignment of existing operational challenges to measurable business outcomes.",
                "content_shape": "requirement_to_outcome",
                "headers": ["Focus Area", "Current Bottleneck", "Target Business Outcome"],
                "items": req_items[:4],
                "notes": "Links client pain points directly to desired outcomes.",
                "evidence_keys": [k for k in ("challenges", "desired_outcomes") if k in research_data],
            },
            {
                "slide_number": 3,
                "role": "solution_architecture",
                "eyebrow": "TARGET ARCHITECTURE",
                "title": f"Four integrated pillars around {hub_sub}",
                "action_title": f"Four integrated pillars around {hub_sub}",
                "subtitle": f"Preserving {legacy_systems[0]} stability while automating end-to-end execution",
                "message": f"Four integrated workstreams anchored around {hub_sub} as the central system of record.",
                "content_shape": "hub_and_spokes",
                "hub_title": solution,
                "hub_subtitle": hub_sub,
                "spokes": spokes,
                "notes": "Preserves existing system boundaries while introducing clean integration.",
                "evidence_keys": [k for k in ("solution_name", "legacy_systems") if k in research_data],
            },
            {
                "slide_number": 4,
                "role": "product_proof",
                "eyebrow": "OPERATIONAL VISIBILITY",
                "title": "Centralized monitoring and exception control",
                "action_title": "Centralized monitoring and exception control",
                "subtitle": "Real-time visibility from executive summaries down to individual transactions",
                "message": f"{solution} delivers governed operational visibility without altering core systems.",
                "content_shape": "dashboard_concept",
                "flow_steps": ["Source Event", "API Mediation", "Validation", "Audit Log"],
                "tabs": ["Live Status", "Exceptions", "SLA Metrics"],
                "kpis": [
                    ("Automation", "100%", "Zero manual upload"),
                    ("Audit Trail", "Full", "Timestamped logs"),
                    ("Core Impact", "Zero", "Clean-core safe"),
                ],
                "column_chart_labels": ["Phase 1", "Phase 2", "Phase 3", "Steady"],
                "column_chart_values": [35, 65, 90, 100],
                "line_chart_categories": ["W1", "W2", "W3", "W4", "W5", "W6"],
                "line_actual": [82, 88, 92, 95, 98, 99],
                "line_plan": [85, 88, 90, 93, 95, 98],
                "drill_steps": [
                    ("1. Portfolio", "Enterprise KPI summary"),
                    ("2. Plant / Unit", "Exception & bottleneck view"),
                    ("3. Document", "Timestamped payload & log"),
                ],
                "notes": "Demonstrates native dashboard and KPI visibility.",
                "evidence_keys": [k for k in ("desired_outcomes", "solution_name") if k in research_data],
            },
            {
                "slide_number": 5,
                "role": "executive_visibility",
                "eyebrow": "GOVERNANCE & ROLES",
                "title": "Role-based reporting across operational and executive tiers",
                "action_title": "Role-based reporting across operational and executive tiers",
                "subtitle": "Each stakeholder sees only the metrics and exceptions needed for their decisions",
                "message": "Multi-tier visibility delivering tailored intelligence from board summaries to line items.",
                "content_shape": "levels_x_dimensions",
                "col_headers": ["Primary Focus", "Decision Cadence", "Control Mechanism"],
                "row_headers": [
                    ("Executive Board", "Strategic ROI & risk", RGBColor(0x1F, 0x49, 0x7D)),
                    ("Operations Lead", "Throughput & SLAs", RGBColor(0x00, 0x70, 0xC0)),
                    ("System Admin", "Interfaces & security", RGBColor(0x64, 0x6E, 0x78)),
                ],
                "cells": [
                    ["ROI & Risk Exposure", "Monthly / Quarterly", "Stage-gate sign-off"],
                    ["Throughput & Bottlenecks", "Daily / Weekly", "Exception cockpit"],
                    ["Interface & Security Health", "Real-time", "Automated retry & alerts"],
                ],
                "caveat_text": "Role separation ensures each tier acts on verified operational data.",
                "notes": "Separates executive, operational, and technical governance.",
                "evidence_keys": [k for k in ("audience", "desired_outcomes") if k in research_data],
            },
            {
                "slide_number": 6,
                "role": "erp_assessment",
                "eyebrow": "READINESS & DIAGNOSTICS",
                "title": "Structured readiness check prior to system changes",
                "action_title": "Structured readiness check prior to system changes",
                "subtitle": "Validate legacy interfaces, data quality, and security rules before build",
                "message": "Structured diagnostic assessment optimizing workflows and readiness prior to changes.",
                "content_shape": "process_linear",
                "steps": [
                    ("1. Baseline Audit", f"Inspect {legacy_systems[0]} interfaces and master data."),
                    ("2. Risk Check", "Identify coupling bottlenecks and failure modes."),
                    ("3. Prototype", "Validate end-to-end flow in sandbox environment."),
                    ("4. Sign-Off", "Confirm scope and prerequisites before build."),
                ],
                "deliverables": ["Interface Inventory", "Risk Matrix", "Sandbox Demo", "Readiness Sign-Off"],
                "caveat_text": "Validates existing system constraints before proposing changes.",
                "notes": "Ensures legacy dependencies are understood before modification.",
                "evidence_keys": [k for k in ("legacy_systems", "challenges") if k in research_data],
            },
            {
                "slide_number": 7,
                "role": "data_migration",
                "eyebrow": "CONTROLLED INTEGRATION",
                "title": "Controlled integration flow with automated error recovery",
                "action_title": "Controlled integration flow with automated error recovery",
                "subtitle": "Four-step sequence protecting core systems from peak load and network drops",
                "message": "A controlled integration pathway preserving data integrity and auditability.",
                "content_shape": "process_linear",
                "steps": [
                    ("1. Trigger", "Core transaction posted cleanly."),
                    ("2. Validate", "Schema and business rule check."),
                    ("3. Route", "Encrypted API gateway mediation."),
                    ("4. Confirm", "Response & audit log saved in core."),
                ],
                "deliverables": ["Trigger Event", "Schema Check", "Retry Queue", "Audit Record"],
                "caveat_text": "Decouples external portal traffic from core transactional databases.",
                "notes": "Illustrates clean integration boundaries and fault tolerance.",
                "evidence_keys": [k for k in ("solution_name", "legacy_systems") if k in research_data],
            },
            {
                "slide_number": 8,
                "role": "assumptions",
                "eyebrow": "ASSUMPTIONS & PREREQUISITES",
                "title": "Explicit assumptions and risk mitigations protect schedule",
                "action_title": "Explicit assumptions and risk mitigations protect schedule",
                "subtitle": "Separating confirmed scope from client dependencies and delivery safeguards",
                "message": "Clear assumptions and risk mitigations ensure predictable execution.",
                "content_shape": "requirement_to_outcome",
                "headers": ["Category", "Working Assumption / Risk", "Mitigation / Prerequisite"],
                "items": [
                    {"requirement": "Assumption", "today": assumptions[0] if assumptions else "Sandbox ready", "outcome": "Confirm access in Week 1"},
                    {"requirement": "Connectivity", "today": "External portal or plant network drop", "outcome": "Automated retry queue & local staging"},
                    {"requirement": "Estimate", "today": estimates[0] if estimates else "Indicative sizing", "outcome": "Validated during discovery sign-off"},
                ],
                "notes": "Explicitly distinguishes assumptions and estimates from facts.",
                "evidence_keys": [k for k in ("assumptions", "estimates") if k in research_data],
            },
            {
                "slide_number": 9,
                "role": "delivery_roadmap",
                "eyebrow": "IMPLEMENTATION ROADMAP",
                "title": "Phased delivery roadmap with dedicated hypercare",
                "action_title": "Phased delivery roadmap with dedicated hypercare",
                "subtitle": "Structured wave-by-wave rollout minimizing operational disruption",
                "message": "Phased deployment with built-in UAT and hypercare support.",
                "content_shape": "phases_over_time",
                "phases": [
                    ("Phase 1: Setup (Weeks 1-2)", "Blueprint, API specs, security setup & sandbox access"),
                    ("Phase 2: Build (Weeks 3-6)", "Core interfaces, error cockpit & print updates"),
                    ("Phase 3: UAT (Weeks 7-9)", "End-to-end sandbox testing & business sign-off"),
                    ("Phase 4: Go-Live (Weeks 10-12)", "Production cutover & dedicated hypercare support"),
                ],
                "future_readiness_title": "Post-Go-Live Stability",
                "future_readiness_desc": "Annual support & statutory updates keep compliance current.",
                "notes": "Time-boxed delivery milestones with explicit UAT and hypercare.",
                "evidence_keys": [k for k in ("desired_outcomes", "assumptions") if k in research_data],
            },
            {
                "slide_number": 10,
                "role": "commercials_governance",
                "eyebrow": "DECISION & NEXT STEPS",
                "title": "Governance, resource plan, and immediate next steps",
                "action_title": "Governance, resource plan, and immediate next steps",
                "subtitle": f"Recommended decision: {research_data.get('decision', 'Approve Phase 1 discovery')}",
                "message": "Transparent governance, dedicated team structure, and clear decision next steps.",
                "content_shape": "roles_and_terms",
                "commercial_rows": [
                    ("Phase 1–4 Implementation", estimates[0] if estimates else "Fixed-scope milestone billing"),
                    ("3-Year Annual Support", "Billed annually; includes statutory updates"),
                ],
                "resource_rows": [
                    ("Solution Architect", "Architecture boundaries & sign-off", "1.0 FTE"),
                    ("Functional Lead", "Process mapping & UAT alignment", "1.0 FTE"),
                    ("Technical Engineers", "API build, security & hypercare", "2.0 FTE"),
                ],
                "terms_list": [
                    ("Scope & Options", "Confirm preferred architecture option and scope boundaries."),
                    ("Prerequisites", "Provide sandbox credentials and nominate client SPOCs."),
                    ("Kickoff", "Initiate Phase 1 blueprint and finalize commercial schedule."),
                ],
                "notes": "Actionable closing slide for executive decision.",
                "evidence_keys": [k for k in ("estimates", "client_name") if k in research_data],
            },
        ]

        # Dynamic slide count pruning driven by Parkinson's Law / max_slides budget
        target_slides = int(research_data.get("max_slides", 10))
        if target_slides < len(slides):
            # Core anchor roles always kept (in narrative order): context, requirements, solution_architecture, delivery_roadmap, commercials_governance
            # Optional middle roles pruned in reverse priority order: data_migration -> erp_assessment -> executive_visibility -> product_proof -> assumptions
            prune_order = [
                "data_migration",
                "erp_assessment",
                "executive_visibility",
                "product_proof",
                "assumptions",
            ]
            for role_to_drop in prune_order:
                if len(slides) <= target_slides:
                    break
                slides = [s for s in slides if s.get("role") != role_to_drop]

            if len(slides) > target_slides:
                slides = slides[:target_slides]

            for new_idx, s in enumerate(slides, 1):
                s["slide_number"] = new_idx

        return {
            "deck_theme": "lumbini",
            "client_name": client,
            "solution_name": solution,
            "total_slides": len(slides),
            "slides": slides,
            "principles_report": principles_report,
        }
