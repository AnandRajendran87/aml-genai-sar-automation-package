def generate_sar_draft(case: dict) -> dict:
    """Generate a source-grounded SAR draft from verified case data only."""
    customer_id = case.get("customer_id", "UNKNOWN")
    period = case.get("activity_period", "the reviewed period")
    reasons = case.get("reason_codes", [])
    transactions = case.get("transaction_summary", "No transaction summary provided.")
    investigator_notes = case.get("investigator_notes", "No investigator notes provided.")

    narrative = (
        f"During {period}, activity associated with customer {customer_id} was reviewed "
        f"for potential suspicious financial activity. The reviewed activity included: {transactions}. "
        f"The primary risk indicators identified were: {', '.join(reasons) if reasons else 'not specified'}. "
        f"Investigator notes indicate: {investigator_notes}. "
        "This draft is generated for investigator review and requires human validation before filing."
    )

    return {
        "sar_draft_narrative": narrative,
        "requires_human_approval": True,
        "source_grounding": {
            "customer_id": customer_id,
            "activity_period": period,
            "reason_codes": reasons,
            "transaction_summary": transactions,
            "investigator_notes": investigator_notes
        }
    }
