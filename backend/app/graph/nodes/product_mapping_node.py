from langchain_core.prompts import ChatPromptTemplate
from app.graph.state import MisSellState
from app.config import get_llm
from app.models import ConversationInput

def product_mapping_node(state: MisSellState) -> MisSellState:
    if state.product_type:
        return state
    
    if state.conversation.product_type:
        state.product_type = state.conversation.product_type
        return state

    # If missing, ask LLM
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Given this transcript, which product is being sold? "
        "Choose exactly one from: CreditCard, PersonalLoan, HomeLoan, ULIP, HealthInsurance, BNPL, Warranty, Subscription. "
        "Return ONLY the product name.\n\n"
        "Transcript: {transcript}"
    )
    chain = prompt | llm
    
    try:
        response = chain.invoke({"transcript": state.normalized_transcript[:2000] if state.normalized_transcript else ""})
        state.product_type = response.content.strip().split()[0]
    except Exception as e:
        state.product_type = "Unknown"
        
    return state
