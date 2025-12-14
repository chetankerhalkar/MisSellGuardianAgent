from typing import Optional, List
from dataclasses import dataclass
from datetime import datetime
from app.models import (
    ConversationInput,
    DisclosureCheckResult,
    RiskFlag,
    RiskLevel,
)

@dataclass
class MisSellState:
    conversation: ConversationInput
    normalized_transcript: Optional[str] = None
    product_type: Optional[str] = None
    mandatory_disclosures: Optional[List[str]] = None
    forbidden_patterns: Optional[List[str]] = None
    disclosure_results: Optional[List[DisclosureCheckResult]] = None
    risk_flags: Optional[List[RiskFlag]] = None
    risk_score: Optional[int] = None
    risk_level: Optional[RiskLevel] = None
    compliance_summary: Optional[str] = None
    coaching_summary: Optional[str] = None
    analyzed_at: Optional[datetime] = None
    analyzed_by_agent_name: Optional[str] = None
