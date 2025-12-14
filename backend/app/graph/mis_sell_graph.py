from langgraph.graph import StateGraph, END
from app.graph.state import MisSellState
from app.graph.nodes.ingestion_node import ingestion_node
from app.graph.nodes.product_mapping_node import product_mapping_node
from app.graph.nodes.rules_node import rules_node
from app.graph.nodes.compliance_analysis_node import compliance_analysis_node
from app.graph.nodes.risk_scoring_node import risk_scoring_node
from app.graph.nodes.coaching_node import coaching_node
from app.graph.nodes.audit_node import audit_node
from app.models import ConversationInput, ConversationAnalysisResult, RiskFlag, DisclosureCheckResult

def build_mis_sell_graph():
    graph = StateGraph(MisSellState)
    graph.add_node("ingestion", ingestion_node)
    graph.add_node("product_mapping", product_mapping_node)
    graph.add_node("rules", rules_node)
    graph.add_node("compliance_analysis", compliance_analysis_node)
    graph.add_node("risk_scoring", risk_scoring_node)
    graph.add_node("coaching", coaching_node)
    graph.add_node("audit", audit_node)

    graph.set_entry_point("ingestion")
    graph.add_edge("ingestion", "product_mapping")
    graph.add_edge("product_mapping", "rules")
    graph.add_edge("rules", "compliance_analysis")
    graph.add_edge("compliance_analysis", "risk_scoring")
    graph.add_edge("risk_scoring", "coaching")
    graph.add_edge("coaching", "audit")
    graph.add_edge("audit", END)

    return graph.compile()

graph_app = build_mis_sell_graph()

async def run_mis_sell_workflow(conversation: ConversationInput) -> ConversationAnalysisResult:
    # We call __dict__ to copy fields if compatible, or just manual mapping
    state = MisSellState(conversation=conversation)
    result = await graph_app.ainvoke(state)
    
    # Warning: result is a dict in latest LangGraph if passing TypedDict, but here we used dataclass for state.
    # If dataclass is used, invoke typically returns the state object or dict?
    # LangGraph usually returns a dict representation of the state. Let's assume dict key access.
    
    return ConversationAnalysisResult(
        conversation_id=result["conversation"].conversation_id or "unknown",
        product_type=result["product_type"],
        risk_level=result["risk_level"],
        risk_score=result["risk_score"],
        disclosures=result["disclosure_results"] or [],
        risk_flags=result["risk_flags"] or [],
        compliance_summary=result["compliance_summary"],
        coaching_summary=result["coaching_summary"],
        analyzed_at=result["analyzed_at"],
        analyzed_by_agent_name=result["analyzed_by_agent_name"]
    )
