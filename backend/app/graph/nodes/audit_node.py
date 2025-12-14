from datetime import datetime
from sqlmodel import Session
from app.graph.state import MisSellState
from app.models import ConversationAnalysisResult
from app.db import engine
from app.repositories import save_analysis

def audit_node(state: MisSellState) -> MisSellState:
    state.analyzed_at = datetime.utcnow()
    state.analyzed_by_agent_name = "MisSellGuardian v1"
    
    result = ConversationAnalysisResult(
        conversation_id=state.conversation.conversation_id or "unknown",
        product_type=state.product_type or "Unknown",
        risk_level=state.risk_level,
        risk_score=state.risk_score,
        disclosures=state.disclosure_results or [],
        risk_flags=state.risk_flags or [],
        compliance_summary=state.compliance_summary or "",
        coaching_summary=state.coaching_summary or "",
        analyzed_at=state.analyzed_at,
        analyzed_by_agent_name=state.analyzed_by_agent_name
    )
    
    with Session(engine) as session:
        save_analysis(session, result)
        
    return state
