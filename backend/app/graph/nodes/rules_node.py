from app.graph.state import MisSellState

MANDATORY_DISCLOSURES = {
    "CreditCard": ["Annual Fee", "Interest Rate (APR)", "Late Payment Charges"],
    "ULIP": ["Lock-in Period", "Market Risks", "Surrender Charges"],
    "HealthInsurance": ["Waiting Period", "Exclusions", "Co-pay"],
    "BNPL": ["Late Fees", "Repayment Date", "Credit Score Impact"],
}

FORBIDDEN_PATTERNS = {
    "CreditCard": ["Lifetime free unless specific offer", "No hidden charges"],
    "ULIP": ["Guaranteed returns", "Double your money"],
    "HealthInsurance": ["Covers everything"],
    "BNPL": ["Free money", "No check"],
}

def rules_node(state: MisSellState) -> MisSellState:
    pt = state.product_type
    state.mandatory_disclosures = MANDATORY_DISCLOSURES.get(pt, ["General Terms"])
    state.forbidden_patterns = FORBIDDEN_PATTERNS.get(pt, ["Misleading promises"])
    return state
