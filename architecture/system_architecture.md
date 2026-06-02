# AML and GenAI-Assisted SAR Automation Architecture

```mermaid
flowchart TD
    A[Transactions / KYC / Customer Profiles / External Risk Data] --> B[Data Ingestion & Normalization]
    B --> C[Data Quality & Entity Resolution]
    C --> D[AML Feature Engineering]
    D --> E[AI-Based Transaction Monitoring]
    E --> F[Dynamic AML Risk Scoring]
    F --> G[Explainability Layer]
    F --> H[Alert Prioritization]
    H --> I[Case Enrichment]
    I --> J[Investigator Review]
    G --> J
    J --> K{Suspicious Activity Confirmed?}
    K -->|No| L[Close / Document Rationale]
    K -->|Yes| M[GenAI-Assisted SAR Drafting]
    M --> N[Evidence Traceability Check]
    N --> O[Human Approval]
    O --> P[SAR Filing Workflow]
    P --> Q[Audit Logs & Governance]
    F --> R[Model Monitoring & Drift Detection]
    M --> S[Narrative Quality Controls]
    R --> Q
    S --> Q
```

## Architecture Description
The platform ingests transactions, KYC records, customer profiles, and external risk indicators. Data is normalized, validated, and enriched before feature engineering creates transaction velocity, behavioral deviation, peer comparison, counterparty risk, and network indicators.

AI-based AML models generate risk scores and explainable outputs. Alerts are prioritized and enriched for investigator review. When suspicious activity is confirmed, a GenAI assistant creates a source-grounded SAR draft based only on verified case facts. Human review and approval remain mandatory before filing.
