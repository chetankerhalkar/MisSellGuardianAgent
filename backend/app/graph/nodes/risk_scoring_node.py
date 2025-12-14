from app.graph.state import MisSellState
from app.models import RiskLevel

def risk_scoring_node(state: MisSellState) -> MisSellState:
    # Logic:
    # Base score = 0
    # +10 for each missing disclosure
    # + (severity * 5) for each risk flag
    
    score = 0
    
    if state.disclosure_results:
        for d in state.disclosure_results:
            if not d.mentioned:
                score += 10
    
    if state.risk_flags:
        for f in state.risk_flags:
            score += (f.severity * 5)
            
    # Cap score at 100? Or unbounded? Let's cap at 100.
    score = min(score, 100)
    
    state.risk_score = score
    
    if score < 20:
        state.risk_level = RiskLevel.low
    elif score < 60:
        state.risk_level = RiskLevel.medium
    else:
        state.risk_level = RiskLevel.high
        
    return state
