# Phase 3 Target Architecture: Process-Oriented Presentation Intelligence Product

> [!IMPORTANT]
> **Approval Boundary (Section 13):** Per Phase 3 governance, **zero code has been modified, no commits have been created, and `feat/governed-thinking-principles` has not been merged into `main`**. This architecture specification is submitted for human review and approval prior to implementation.

---

## 1. Current-State Architecture Assessment

### Verified Baseline (`feat/governed-thinking-principles` @ `110080e`)
- **MCP Surface (`ppt_mcp_server.py`):** 53 `@mcp.tool` functions exposed flatly—mixing low-level shape primitives (`add_text`, `add_shape`, `add_picture`), 60 visual primitive renderers, specialized diagram engines (`render_process_flow_diagram`, `render_swimlane_diagram`, `render_maturity_assessment`), scrutiny tools (`list_perspectives`, `apply_perspective`, `run_scrutiny`), UX tools (`validate_deck`, `audit_slide_ux`), and pipeline orchestrators (`generate_presentation_pipeline`, `compose_architecture_deck`, `generate_narrative_presentation`).
- **Pipeline Layer (`pipeline/`):** `storyline.py` (Minto Pyramid + 10-slide proposal skeleton), `visual_plan.py` (grammar scoring), `renderer.py` (`DeckRenderer` + `LumbiniPrimitives` + `theme_patcher.py`), `qa.py` (`QualityGate`), `governance.py` (native editability, `.governance.json` traceability, SHA-256 reproducibility), `distill.py`, `nexus_research.py`, `panel_review.py`.
- **Knowledge & Skills:** 7 workspace skills (`.agents/skills/`), 10 Enterprise Thinking Principles (`knowledge/principles/*.md` + `design_system/principles.py`), 14 Scrutiny Perspectives (`design_system/scrutiny.py`), 13 Architecture Review Lenses (`design_system/architecture_review.py`).
- **Strengths:** 18/18 regression tests passing, native editable PPTX output, deterministic storyline/render, `.governance.json` audit trail.
- **Structural Gaps:**
  1. **Tool-Oriented Discovery Burden:** Agents must navigate 53 flat tools without a unified stateful lifecycle.
  2. **Static Storyline Skeleton:** `StorylinePlanner.plan_proposal_storyline` still builds a fixed 10-slide sequence rather than dynamically pruning/expanding slides per Parkinson's Law budgets.
  3. **Cover Geometry Friction:** `LumbiniPrimitives.render_cover` places `illus.png` at top-left where long cover titles (`y=2.45"`) can slightly touch the illustration edge.
  4. **Ad-Hoc Knowledge & Lens Coupling:** The 14 scrutiny lenses and 10 thinking principles are invoked separately rather than as governed gates inside one lifecycle.
  5. **No Upstream Invalidation:** Changing the brief or audience does not automatically invalidate downstream storyline, visual specs, or rendered decks.

---

## 2. Target-State Process-Oriented Architecture

```mermaid
flowchart LR
    subgraph User_Interface["User & Agent Facing Orchestration (6 Primary Capabilities)"]
        O1["1. start_presentation_lifecycle"]
        O2["2. advance_lifecycle_stage"]
        O3["3. revise_lifecycle_stage"]
        O4["4. inspect_lifecycle_state"]
        O5["5. record_human_verdict"]
        O6["6. promote_institutional_knowledge"]
    end

    subgraph Lifecycle_Core["One Governed Presentation Lifecycle (7 Stages)"]
        S1["Stage 1: Brief"] --> S2["Stage 2: Audience & Decision"]
        S2 --> S3["Stage 3: Storyline"]
        S3 --> S4["Stage 4: Visual Choice"]
        S4 --> S5["Stage 5: Build"]
        S5 --> S6["Stage 6: Render & Review"]
        S6 --> S7["Stage 7: Delivery & Approval"]
    end

    subgraph Internal_Engines["Internal Specialist Engines (Preserved 53-Tool Capabilities)"]
        E1["Principles & Assumption Engine"]
        E2["Storyline & Dynamic Budget Engine"]
        E3["Visual Grammar & 60+ Primitives"]
        E4["Lumbini Renderer & Native OOXML"]
        E5["14-Lens Scrutiny & Semantic QA"]
        E6["Institutional Knowledge Registry"]
    end

    User_Interface --> Lifecycle_Core
    Lifecycle_Core <--> Internal_Engines
```

**Core Design Philosophy (SAP Analogy):** Just as an SAP user executes *Order-to-Cash* without calling individual ABAP function modules (`BAPI_SALESORDER_CREATEFROMDAT2`), users and AI agents interact with **one governed lifecycle** while specialist engines execute internally behind stage gates.

---

## 3. Lifecycle Stage Definitions and Responsibilities

| Stage | Inputs | Outputs | Mandatory Validation Gate | Persisted State |
| :--- | :--- | :--- | :--- | :--- |
| **1. Understand Brief** | Raw brief, source docs, constraints | Structured `BriefSpec`, execution profile (`Standard` / `Advanced` / `High-Stakes`), claim classification | Unquestioned Assumption Check; profile criteria scored | `brief.json`, `profile_decision` |
| **2. Audience & Decision** | `BriefSpec`, target roles | `AudienceDecisionSpec`, decision criteria, time/slide budget (Parkinson's Law) | Decision question & audience roles non-empty | `audience_decision.json` |
| **3. Develop Storyline** | `BriefSpec`, `AudienceDecisionSpec`, Knowledge Patterns | Dynamic `StorylineSpec` (pruned/expanded to budget), `evidence_keys` | Action titles $\le 9$ words, zero buzzwords, zero cross-slide fact duplication | `storyline.json`, `principle_decisions` |
| **4. Select Visuals** | `StorylineSpec`, relationship semantics | `VisualPlanSpec` (chosen grammar + rationale per slide, layout diversity check) | $\le 2$ consecutive identical layouts; semantic fit rationale | `visual_plan.json` |
| **5. Build Presentation** | `VisualPlanSpec`, Lumbini Theme | Native `.pptx` (`render_cover` spacing fixed, `ensure_powerpoint_compatible_order`) | `verify_native_editability` = PASS; `check_principle_name_leakage` = clean | `<deck>.pptx` |
| **6. Render & Review** | `<deck>.pptx`, `StorylineSpec` | 1080p PNGs, Structural QA (`qa_pptx`/`QualityGate`), Semantic Visual QA, 14-Lens Scrutiny findings | Zero blocking structural errors; semantic checks & lenses logged | `qa_report.json`, `scrutiny_log.json`, PNGs |
| **7. Deliver with Quality Evidence** | Verified `.pptx`, `.governance.json`, review logs | Delivery bundle + **Pending Human Verdict** state | Human reviewer verdict recorded (`APPROVED` / `REVISION_REQUIRED`) | `delivery_manifest.json`, `.governance.json` |

---

## 4. Standard, Advanced, and High-Stakes Execution Model

Profile selection uses **multi-factor scoring** (not slide count alone):
$$\text{Risk/Complexity Score} = f(\text{Audience Seniority}, \text{Financial/Strategic Stakes}, \text{System Coupling}, \text{Regulatory Exposure})$$

| Dimension | **Standard** Profile | **Advanced** Profile | **High-Stakes** Profile |
| :--- | :--- | :--- | :--- |
| **Typical Use** | Routine updates, 5-slide overviews, simple internal briefs | SAP proposals, MES architectures, process redesign, transformation roadmaps | CXO/Board investment decisions, major architecture approvals, high-value bids |
| **Journey** | Brief $\rightarrow$ Storyline $\rightarrow$ Build $\rightarrow$ QA $\rightarrow$ Delivery | Full 7 stages + contextual scrutiny lenses | Full 7 stages + **all 14 lenses evaluated** (applied or skipped with rationale) |
| **Thinking Principles** | 1–3 mandatory + Occam's Razor | 1–3 mandatory + relevant 4–10 | 1–3 mandatory + full 4–10 evaluation + conflict resolution |
| **Scrutiny Lenses** | Skipped (lightweight) | Relevant domain lenses (e.g., Brandl, McClellan, Ross, Goldratt) | All 14 lenses evaluated; findings & accept/reject decisions logged |
| **Approval Gate** | Automated QA + Presenter check | Structural + Semantic QA + Lead Architect review | Mandatory independent Human Verdict before external delivery |

---

## 5. User-Facing Orchestration vs. Internal Specialist Engines

- **User-Facing Orchestration Layer (6 Primary Entry Points):** Guides agents through the 7 stages, manages state transitions, and enforces human approval gates.
- **Internal Specialist Engines:** All 53 existing tools remain **fully functional and backward-compatible** for direct invocation by specialist agents, automated tests, or administrators, while normal presentation workflows route through the governed lifecycle.

---

## 6. Mapping of All 53 Existing MCP Tools into the Target Architecture

| Lifecycle Role / Layer | Existing MCP Tools (53 Total — All Preserved) | Target Status |
| :--- | :--- | :--- |
| **Primary Orchestrators** | `generate_presentation_pipeline`, `compose_architecture_deck`, `generate_narrative_presentation`, `generate_scenario_presentation` | Wrapped/aligned to 7-stage governed lifecycle (`Standard` / `Advanced` / `High-Stakes`) |
| **Stage 3–4 Planning** | `plan_storyline`, `plan_visuals`, `list_narrative_sections`, `list_narrative_frameworks`, `list_dashboard_archetypes`, `list_architecture_templates`, `list_table_archetypes`, `list_layouts`, `list_themes`, `analyze_manufacturing_semantics` | Internal planning engines (directly callable by specialists) |
| **Stage 5 Rendering Primitives** | `render_deck`, `render_visual_primitive`, `list_visual_primitives`, `render_semantic_slide`, `render_executive_dashboard`, `render_enterprise_architecture_diagram`, `render_enterprise_table`, `render_low_density_slide`, `render_process_flow_diagram`, `render_swimlane_diagram`, `render_transformation_bridge`, `render_maturity_assessment`, `render_closed_loop_manufacturing`, `render_phase_wise_delivery_plan` | Internal rendering engines (native PowerPoint objects only) |
| **Low-Level OOXML Tools** | `create_presentation`, `add_slide`, `delete_slide`, `add_text`, `add_bullet_points`, `add_split_cards`, `add_shape`, `add_picture`, `add_table`, `get_presentation_info`, `search_replace_text` | Specialist / Admin low-level primitives (preserved) |
| **Stage 6 Review & QA** | `qa_deck`, `audit_presentation_quality`, `export_presentation_with_quality_gate`, `evaluate_visual_density`, `validate_deck`, `audit_slide_ux`, `list_architecture_review_lenses`, `review_presentation_architecture` | Stage 6 Automated Structural & UX Gate engines |
| **14-Lens Scrutiny** | `list_perspectives`, `get_perspective`, `apply_perspective`, `record_perspective_review`, `scrutiny_status`, `run_scrutiny` | Stage 6 Executive Scrutiny Gate (mandatory evaluation in High-Stakes) |

---

## 7. Integration Model for Seven Existing Skills

1. `governed-presentation-orchestration`: Master conductor for the 7-stage lifecycle & 10 Thinking Principles.
2. `presentation-storytelling`: Enforces Minto Pyramid, action titles, single-allocation fact rule in **Stage 3**.
3. `lumbini-design-system`: Enforces brand tokens, `Inter` typography, cover/content masters in **Stage 5**.
4. `data-viz-and-dashboards`: Enforces native charts, KPI deltas, and data provenance in **Stage 4 & Stage 5**.
5. `pptx-render-and-qa`: Enforces OOXML safety, placeholder cleanup, and pre-flight QA in **Stage 5 & Stage 6**.
6. `sap-consulting-principles`: Guides SAP S/4HANA, SD/O2C, and clean-core reasoning in **Stage 1–3 & Stage 6**.
7. `transformation-narrator` + `transformation-nexus-research`: Guide MES/manufacturing transformation framing and 7 analytical research lenses in **Stage 1–3**.

---

## 8. Knowledge-Layer Architecture & Controlled Approval Lifecycle

```mermaid
flowchart LR
    K1["1. Draft Knowledge<br/>(Lesson learned / New pattern)"] -->|Peer / Architect Review| K2["2. Reviewed Knowledge<br/>(Evidence & provenance checked)"]
    K2 -->|Explicit Human Approval| K3["3. Approved Organisational Knowledge<br/>(Active in Stage 3-4 retrieval)"]
    K3 -->|Superseded / Outdated| K4["4. Retired / Superseded"]
```

- **Directory Structure:** `knowledge/` organized into `principles/` (existing 10), `patterns/` (SAP S/4HANA, SAP SD/O2C, SAP–MES, ISA-95, transformation business cases), `storylines/` (approved structures), and `lessons/` (post-review learnings).
- **Governance Rule:** Every knowledge item carries `id`, `version`, `owner`, `provenance`, `lifecycle_status` (`draft | reviewed | approved | retired`), and `approval_record`. **Nothing enters `approved` status automatically from a presentation correction without explicit human authorization.**

---

## 9. Integration Model for the Ten Thinking Principles

| Stage | Mandatory Disciplines (1–3) | Contextual Principles (4–10) |
| :--- | :--- | :--- |
| **1. Brief** | **Chesterton's Fence**: Capture existing systems/constraints | **Unquestioned Assumption Check**: Separate facts, assumptions, estimates |
| **2. Audience & Decision** | **Parkinson's Law**: Set slide & time budget | **Dunning-Kruger**: Calibrate audience/org readiness |
| **3. Storyline** | **Parkinson's Law**: Dynamic slide pruning/expansion (`StorylinePlanner`) | **Pareto**: Lead with 20% vital-few drivers; **Lindy**: Proven standards |
| **4. Visual Choice** | **Diminishing Returns**: Cap KPI/diagram density | **Occam's Razor**: Simplest effective visual vs **Butterfly Effect**: coupling |
| **5. Build** | **Chesterton's Fence**: Preserve native template & editability | **Lindy**: Reusable native primitives |
| **6. Render & Review** | **Diminishing Returns**: Stop polishing once decision clarity is met | **Murphy's Law**: Stress-test failure/offline/rollback coverage |
| **7. Delivery** | **Parkinson's Law**: Concise executive brief | **Unquestioned Assumption Check**: Surface open prerequisites to human approver |

---

## 10. Integration Model for the 14 Scrutiny Lenses

- **Standard:** Not required.
- **Advanced:** Domain-relevant lenses auto-recommended (e.g., *Dennis Brandl* + *Michael McClellan* + *Eliyahu Goldratt* for MES; *Jeanne Ross* + *George Westerman* for ERP/Strategy).
- **High-Stakes:** All 14 lenses (`01-jeanne-ross` through `14-human-dimension`) evaluated; irrelevant lenses explicitly marked `not_applicable` with reason.
- **Structured Finding Record (Internal Only):** `lens_id`, `reason_for_application`, `finding`, `evidence`, `affected_slide`, `business_implication`, `recommended_correction`, `disposition` (`accepted | rejected`). Never leaked onto client-facing slides.

---

## 11. Semantic Visual Quality Architecture

Distinguishes **Level A: Structural QA** (no overlap, $\ge 12$ pt Inter, native editability, branding) from **Level B: Semantic & Business Communication QA**:
- Links each rendered slide's `storyline.message` + `visual_grammar` + rendered PNG/elements so reviewers evaluate:
  1. Does the visual communicate the intended business relationship?
  2. Does the process/architecture diagram accurately show operational flow, system dependencies, and ownership?
  3. Does the chart support the stated conclusion without unnecessary complexity?
- **Automated Semantic Pre-Checks:** Flags placeholder/literal text (`"label"`, `"value"`), empty right-hand panels, mismatched step-to-deliverable counts, and duplicated challenge rows before human visual review.

---

## 12. Governance, Traceability, and Reproducibility Model

- Retains `.governance.json` sidecar per deck, extending it with:
  - `execution_profile` (`standard | advanced | high_stakes`) + selection rationale
  - `lifecycle_stage_history` (timestamps, actors, gate outcomes)
  - `scrutiny_findings` (14-lens findings & dispositions)
  - `semantic_qa_report` + `human_verdict` (`pending | approved | changes_requested`)
- Preserves deterministic `input_sha256`, `server_version`, `knowledge_layer_version`, Git SHA, and explicit non-determinism notes.

---

## 13. State Management and Dependency Invalidation Model

Each deck maintains a persistent `DeckLifecycleState` (`<deck>.state.json`):
- **Stage Dependencies:** `Brief (v1)` $\rightarrow$ `Audience (v1)` $\rightarrow$ `Storyline (v1)` $\rightarrow$ `VisualPlan (v1)` $\rightarrow$ `Build (v1)` $\rightarrow$ `Review (v1)`.
- **Upstream Revision Invalidation:** Revising `Stage 1 (Brief)` or `Stage 2 (Audience)` automatically marks downstream artifacts (`Storyline`, `VisualPlan`, `Build`, `Review`, `HumanVerdict`) as `STALE` with reason and requires re-execution before delivery.
- **Revision History:** Appends immutable version snapshots rather than overwriting prior audit trails.

---

## 14. Human Approval and Delivery Model

- **Three Quality Levels Retained:** (1) Automated Structural + Native Editability QA, (2) Visual & Semantic Inspection of rendered PNGs, (3) **Independent Human Verdict**.
- **Delivery Gate:** `export_delivery_bundle` checks `human_verdict.status == "APPROVED"` (with reviewer name and timestamp) for `Advanced` and `High-Stakes` decks before marking a deck `DELIVERABLE`. The server never self-approves.

---

## 15. Backward Compatibility and Migration Strategy

- **Zero Breaking Changes:** All 53 existing `@mcp.tool` signatures remain intact.
- **Phase 2 Recommendations Included in Migration:**
  1. **Dynamic Slide Count & Layout Selection:** Enhance `StorylinePlanner.plan_proposal_storyline` to honor `max_slides` (e.g., 5, 7, 10, 12) driven by `01_parkinsons_law` rather than hardcoding 10 slides.
  2. **Cover Illustration Spacing:** Adjust `LumbiniPrimitives.render_cover` so `title_ph` / `illus.png` maintain a clean safe margin on long multi-line titles.
- **Gradual Adoption:** Existing direct callers continue working; new governed runs use the 7-stage lifecycle wrapper.

---

## 16. Proposed Repository Structure

```text
PPT/
├── ppt_mcp_server.py                 # Existing 53 tools + 6 lifecycle orchestration entry points
├── knowledge/
│   ├── principles/                   # 10 Enterprise Thinking Principles (mandatory 1-3, contextual 4-10)
│   ├── patterns/                     # Draft/Reviewed/Approved/Retired SAP, MES, ISA-95 patterns
│   ├── storylines/                   # Approved storyline templates
│   └── lessons/                      # Controlled review lessons
├── pipeline/
│   ├── lifecycle.py                  # NEW: 7-stage state machine, profile selector & invalidation
│   ├── knowledge_registry.py         # NEW: Provenance, approval status & retrieval
│   ├── semantic_qa.py                # NEW: Semantic visual communication checks
│   ├── governance.py                 # Traceability, reproducibility, native editability, human verdict
│   ├── storyline.py                  # Dynamic slide budget & layout selection
│   ├── visual_plan.py                # Grammar scoring
│   ├── renderer.py                   # Native PPTX + COM schema stability
│   └── qa.py                         # Structural QA
└── design_system/
    ├── principles.py                 # Principles reasoning engine
    ├── scrutiny.py                   # 14 scrutiny lenses
    ├── norman_ux.py                  # UX validator
    └── lumbini/                      # Brand tokens, cover spacing fix, theme patcher
```

---

## 17. Architecture Risks and Trade-Offs

| Risk | Trade-Off / Mitigation |
| :--- | :--- |
| **Over-engineering / Bureaucracy** | Mitigated via Adaptive Execution Profiles (`Standard` stays lightweight; `High-Stakes` gets full rigor). |
| **Knowledge Rot / Bad Lessons** | Mitigated via strict 4-state approval lifecycle (`draft` $\rightarrow$ `reviewed` $\rightarrow$ `approved` $\rightarrow$ `retired`) requiring human sign-off. |
| **Latency on High-Stakes Runs** | Evaluating all 14 lenses adds time; mitigated by fast relevance filtering (`not_applicable` with reason) and caching. |
| **Backward Compatibility Drift** | Mitigated by keeping all 53 tools intact and running the 18-file regression suite on every phase. |

---

## 18. Phased Implementation Roadmap & Acceptance Criteria

1. **Phase 3A — Merge Phase 2 & Core Fixes (Immediate upon approval):**
   - Merge `feat/governed-thinking-principles` (`110080e`) into `main`.
   - Implement dynamic slide count in `StorylinePlanner` + `LumbiniPrimitives.render_cover` spacing fix.
   - *Acceptance:* 18/18 regression tests pass; 5-slide, 7-slide, and 10-slide decks render with zero cover overlap.
2. **Phase 3B — Lifecycle State Machine & Adaptive Profiles (`pipeline/lifecycle.py`):**
   - Implement `Standard` / `Advanced` / `High-Stakes` profile scoring, 7-stage state persistence, and upstream invalidation.
   - *Acceptance:* Brief edit marks downstream storyline/PPTX `STALE`; 6 orchestration entry points operational.
3. **Phase 3C — Institutional Knowledge Registry & Semantic Visual QA (`pipeline/knowledge_registry.py`, `pipeline/semantic_qa.py`):**
   - Implement `draft -> reviewed -> approved -> retired` knowledge workflow, 14-lens structured finding records, semantic QA checks, and independent Human Verdict delivery gate.
   - *Acceptance:* Unapproved knowledge never enters generation; High-Stakes deck blocks delivery until Human Verdict = `APPROVED`; full end-to-end validation across 4 scenarios.
