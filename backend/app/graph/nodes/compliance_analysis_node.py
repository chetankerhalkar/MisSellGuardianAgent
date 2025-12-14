from typing import List, Optional
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from app.graph.state import MisSellState
from app.config import get_llm
from app.models import DisclosureCheckResult, RiskFlag

class ComplianceOutput(BaseModel):
    disclosures: List[DisclosureCheckResult]
    risk_flags: List[RiskFlag]

def compliance_analysis_node(state: MisSellState) -> MisSellState:
    llm = get_llm().with_structured_output(ComplianceOutput)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a compliance officer analyzing a sales call transcript."),
        ("user", """
        Analyze the following transcript for a {product_type} sale.
        
        Mandatory Disclosures to check:
        {mandatory_disclosures}
        
        Forbidden Patterns to watch for:
        {forbidden_patterns}
        
        For each mandatory disclosure, determine if it was clearly mentioned. Provide a quote (snippet) if yes.
        Identify any risk flags where the agent used forbidden patterns or made misleading statements. Assign severity (1-10).
        
        Transcript:
        {transcript}
        """)
    ])
    
    chain = prompt | llm
    
    try:
        result = chain.invoke({
            "product_type": state.product_type,
            "mandatory_disclosures": "\n".join(state.mandatory_disclosures or []),
            "forbidden_patterns": "\n".join(state.forbidden_patterns or []),
            "transcript": state.normalized_transcript
        })
        
        state.disclosure_results = result.disclosures
        state.risk_flags = result.risk_flags
        
    except Exception as e:
        # Fallback empty
        state.disclosure_results = []
        state.risk_flags = []
        # In a real app we might log error or retry
        print(f"Error in compliance analysis: {e}")
        
    return state
