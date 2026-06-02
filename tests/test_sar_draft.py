from src.genai.sar_draft_generator import generate_sar_draft

def test_sar_draft_requires_human_approval():
    draft = generate_sar_draft({
        "customer_id": "CUST-1",
        "activity_period": "January 2026",
        "reason_codes": ["High transaction velocity"],
        "transaction_summary": "Multiple transfers were observed.",
        "investigator_notes": "Review required."
    })
    assert draft["requires_human_approval"] is True
