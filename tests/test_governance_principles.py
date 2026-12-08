import os
import tempfile
import unittest

from pptx import Presentation
from pptx.util import Inches

from design_system.principles import (
    load_principles,
    select_and_apply_principles,
    check_principle_name_leakage,
    MANDATORY_IDS,
)
from pipeline.governance import (
    verify_native_editability,
    build_traceability_record,
    build_generation_record,
    save_governance_record,
)
from pipeline.storyline import StorylinePlanner


class TestGovernedThinkingPrinciples(unittest.TestCase):
    def test_all_10_principles_loaded_with_valid_schema(self):
        catalog = load_principles()
        self.assertEqual(len(catalog), 10)
        for pid, info in catalog.items():
            self.assertTrue(info["valid_schema"], f"Missing sections in {pid}: {info['missing_sections']}")

    def test_mandatory_and_contextual_selection_with_conflict_surfacing(self):
        report = select_and_apply_principles(
            brief="SAP S/4HANA and MES ISA-95 integration option comparison with strict timeline and risk mitigation",
            research_data={"assumptions": ["api_freeze_week_4"], "legacy_systems": ["SAP ECC"]},
            audience="CIO and Plant Director",
            decision="Select integration option",
            scenario_type="mes_architecture",
        )
        for mid in MANDATORY_IDS:
            self.assertIn(mid, report["mandatory_applied"])
        self.assertIn("05_butterfly_effect", report["contextual_selected"])
        self.assertIn("10_occams_razor", report["contextual_selected"])
        self.assertGreaterEqual(len(report["conflicts_surfaced"]), 1)

        # Every principle in decision_log records changed or no-change
        self.assertEqual(len(report["decision_log"]), 10)
        for entry in report["decision_log"]:
            self.assertIn("impact_record", entry)
            self.assertTrue(len(entry["impact_record"]) > 0)

    def test_storyline_planner_backward_compatibility(self):
        res = StorylinePlanner.plan_proposal_storyline(
            "SAP S/4HANA modernization proposal",
            {"client_name": "Acme Steel", "solution_name": "SAP S/4HANA", "challenges": ["Silos"], "desired_outcomes": ["Visibility"]},
        )
        self.assertEqual(res["total_slides"], 10)
        self.assertIn("principles_report", res)
        self.assertIn("slides", res)
        for s in res["slides"]:
            self.assertTrue(s.get("title"), f"Slide {s.get('slide_number')} missing title")
            self.assertTrue(s.get("action_title"), f"Slide {s.get('slide_number')} missing action_title")

    def test_native_editability_and_leakage_checks(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            pptx_path = os.path.join(tmpdir, "sample.pptx")
            prs = Presentation()
            slide = prs.slides.add_slide(prs.slide_layouts[5])
            tb = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(5), Inches(1))
            tb.text_frame.text = "Executive Summary: Clean Core Architecture"
            tbl = slide.shapes.add_table(2, 2, Inches(1), Inches(2.5), Inches(5), Inches(1.5)).table
            tbl.cell(0, 0).text = "Metric"
            tbl.cell(0, 1).text = "Target"
            prs.save(pptx_path)

            editability = verify_native_editability(pptx_path)
            self.assertEqual(editability["status"], "PASS")
            self.assertEqual(editability["totals"]["editable_text_boxes"], 1)
            self.assertEqual(editability["totals"]["native_tables"], 1)
            self.assertEqual(editability["totals"]["flattened_slide_violations"], 0)

            leakage = check_principle_name_leakage(pptx_path, allow_principle_names=False)
            self.assertTrue(leakage["clean"])

    def test_traceability_and_reproducibility_record(self):
        brief = "Executive strategy for multi-plant SAP transformation"
        research = {
            "client_name": "Apex Manufacturing",
            "solution_name": "S/4HANA",
            "challenges": ["Legacy silos"],
            "assumptions": ["Master data cleansed before cutover"],
            "unverified_claims": ["legacy_kpi_baseline"],
        }
        storyline = StorylinePlanner.plan_proposal_storyline(brief, research)
        principles = storyline["principles_report"]
        trace = build_traceability_record(brief, research, storyline, principles)
        self.assertEqual(trace["slide_count"], len(storyline["slides"]))
        self.assertEqual(trace["slides"][0]["slide_number"], 1)

        with tempfile.TemporaryDirectory() as tmpdir:
            pptx_path = os.path.join(tmpdir, "trace_test.pptx")
            prs = Presentation()
            s = prs.slides.add_slide(prs.slide_layouts[5])
            s.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1)).text_frame.text = "Slide 1"
            prs.save(pptx_path)

            editability = verify_native_editability(pptx_path)
            rec = build_generation_record(
                brief=brief,
                research_data=research,
                output_path=pptx_path,
                theme="lumbini",
                audience="Board",
                decision="Approve Phase 1",
                selected_skills=["governed-presentation-orchestration", "lumbini-design-system"],
                principles_report=principles,
                traceability=trace,
                editability=editability,
                qa_report={"status": "PASS", "blocking_count": 0, "warning_count": 0},
            )
            gov_path = save_governance_record(pptx_path, rec)
            self.assertTrue(os.path.exists(gov_path))
            self.assertEqual(len(rec["inputs"]["input_sha256"]), 64)
            self.assertIn("git_branch", rec["versions"])


if __name__ == "__main__":
    unittest.main()
