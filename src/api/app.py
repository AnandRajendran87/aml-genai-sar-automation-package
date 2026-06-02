from fastapi import FastAPI
from pydantic import BaseModel
from src.inference.score_aml_alert import score_aml_alert
from src.genai.sar_draft_generator import generate_sar_draft

app = FastAPI(title="AML and GenAI SAR Automation API")

class AMLAlert(BaseModel):
    amount: float
    transaction_count_24h: int
    customer_risk_score: float
    counterparty_risk_score: float
    geo_risk_score: float
    peer_deviation_score: float

class SARCase(BaseModel):
    customer_id: str
    activity_period: str
    reason_codes: list[str]
    transaction_summary: str
    investigator_notes: str

@app.get("/")
def health_check():
    return {"status": "ok", "service": "aml-genai-sar-automation"}

@app.post("/score-alert")
def score_alert(alert: AMLAlert):
    return score_aml_alert(alert.model_dump())

@app.post("/draft-sar")
def draft_sar(case: SARCase):
    return generate_sar_draft(case.model_dump())
