from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.models import ConversationInput, ConversationAnalysisResult, RiskLevel
from app.graph.mis_sell_graph import run_mis_sell_workflow
from app.db import get_session
from app.repositories import get_analyses, get_analysis_by_id

router = APIRouter()

@router.post("/conversations/analyze", response_model=ConversationAnalysisResult)
async def analyze_conversation(conversation: ConversationInput):
    try:
        result = await run_mis_sell_workflow(conversation)
        return result
    except Exception as e:
        # Log stack trace in real app
        print(e)
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/conversations", response_model=List[ConversationAnalysisResult])
def list_conversations(
    risk_level: Optional[RiskLevel] = None,
    product_type: Optional[str] = None,
    session: Session = Depends(get_session)
):
    return get_analyses(session, risk_level, product_type)

@router.get("/conversations/{conversation_id}", response_model=ConversationAnalysisResult)
def get_conversation(conversation_id: str, session: Session = Depends(get_session)):
    result = get_analysis_by_id(session, conversation_id)
    if not result:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return result
