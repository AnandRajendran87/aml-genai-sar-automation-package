from datetime import datetime, timezone
import json

def create_audit_record(case_id: str, action: str, actor: str, details: dict) -> str:
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "case_id": case_id,
        "action": action,
        "actor": actor,
        "details": details
    }
    return json.dumps(record, indent=2)
