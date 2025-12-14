from app.graph.state import MisSellState

def ingestion_node(state: MisSellState) -> MisSellState:
    # Just simple cleanup for now
    if state.conversation.raw_transcript:
        state.normalized_transcript = state.conversation.raw_transcript.strip()
    return state
