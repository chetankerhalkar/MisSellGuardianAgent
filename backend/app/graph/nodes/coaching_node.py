from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.graph.state import MisSellState
from app.config import get_llm

def coaching_node(state: MisSellState) -> MisSellState:
    llm = get_llm()
    
    # Generate Compliance Summary
    summary_prompt = ChatPromptTemplate.from_template(
        "Generate a short, factual compliance summary for this analysis.\n"
        "Product: {product_type}\n"
        "Risk Level: {risk_level}\n"
        "Score: {score}\n"
        "Missing Disclosures: {missing_disclosures}\n"
        "Risk Flags: {risk_flags}\n"
    )
    
    missing = [d.description for d in (state.disclosure_results or []) if not d.mentioned]
    flags = [f.message for f in (state.risk_flags or [])]
    
    summary_chain = summary_prompt | llm | StrOutputParser()
    state.compliance_summary = summary_chain.invoke({
        "product_type": state.product_type,
        "risk_level": state.risk_level,
        "score": state.risk_score,
        "missing_disclosures": ", ".join(missing),
        "risk_flags": ", ".join(flags)
    })
    
    # Generate Coaching Summary
    coaching_prompt = ChatPromptTemplate.from_template(
        "You are a helpful sales coach. Based on the analysis, provide constructive feedback to the agent.\n"
        "1. What they did well.\n"
        "2. Key areas to improve (focus on missing disclosures and risk flags).\n"
        "Keep it supportive and actionable.\n"
        "Missing: {missing_disclosures}\n"
        "Risks: {risk_flags}\n"
    )
    
    coaching_chain = coaching_prompt | llm | StrOutputParser()
    state.coaching_summary = coaching_chain.invoke({
        "missing_disclosures": ", ".join(missing),
        "risk_flags": ", ".join(flags)
    })
    
    return state
