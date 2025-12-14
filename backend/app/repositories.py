import json
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional, List
from datetime import datetime
from app.models import ConversationAnalysisResult, RiskLevel, DisclosureCheckResult, RiskFlag

# DB Model
class AnalysisRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: str
    product_type: str
    risk_level: RiskLevel
    risk_score: int
    disclosures_json: str
    risk_flags_json: str
    compliance_summary: str
    coaching_summary: str
    analyzed_at: datetime
    analyzed_by_agent_name: str

def save_analysis(session: Session, result: ConversationAnalysisResult) -> AnalysisRecord:
    record = AnalysisRecord(
        conversation_id=result.conversation_id,
        product_type=result.product_type,
        risk_level=result.risk_level,
        risk_score=result.risk_score,
        disclosures_json=json.dumps([d.model_dump() for d in result.disclosures]),
        risk_flags_json=json.dumps([f.model_dump() for f in result.risk_flags]),
        compliance_summary=result.compliance_summary,
        coaching_summary=result.coaching_summary,
        analyzed_at=result.analyzed_at,
        analyzed_by_agent_name=result.analyzed_by_agent_name
    )
    session.add(record)
    session.commit()
    session.refresh(record)
    return record

def get_analyses(session: Session, risk_level: Optional[RiskLevel] = None, product_type: Optional[str] = None) -> List[ConversationAnalysisResult]:
    query = select(AnalysisRecord)
    if risk_level:
        query = query.where(AnalysisRecord.risk_level == risk_level)
    if product_type:
        query = query.where(AnalysisRecord.product_type == product_type)
    
    records = session.exec(query).all()
    results = []
    for r in records:
        results.append(ConversationAnalysisResult(
            conversation_id=r.conversation_id,
            product_type=r.product_type,
            risk_level=r.risk_level,
            risk_score=r.risk_score,
            disclosures=[DisclosureCheckResult(**d) for d in json.loads(r.disclosures_json)],
            risk_flags=[RiskFlag(**f) for f in json.loads(r.risk_flags_json)],
            compliance_summary=r.compliance_summary,
            coaching_summary=r.coaching_summary,
            analyzed_at=r.analyzed_at,
            analyzed_by_agent_name=r.analyzed_by_agent_name
        ))
    return results

def get_analysis_by_id(session: Session, conversation_id: str) -> Optional[ConversationAnalysisResult]:
    query = select(AnalysisRecord).where(AnalysisRecord.conversation_id == conversation_id).order_by(AnalysisRecord.analyzed_at.desc())
    record = session.exec(query).first()
    if record:
        return ConversationAnalysisResult(
            conversation_id=record.conversation_id,
            product_type=record.product_type,
            risk_level=record.risk_level,
            risk_score=record.risk_score,
            disclosures=[DisclosureCheckResult(**d) for d in json.loads(record.disclosures_json)],
            risk_flags=[RiskFlag(**f) for f in json.loads(record.risk_flags_json)],
            compliance_summary=record.compliance_summary,
            coaching_summary=record.coaching_summary,
            analyzed_at=record.analyzed_at,
            analyzed_by_agent_name=record.analyzed_by_agent_name
        )
    return None
