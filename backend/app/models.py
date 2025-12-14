from enum import Enum
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship

class ConversationChannel(str, Enum):
    voice = "Voice"
    chat = "Chat"
    email = "Email"

class RiskLevel(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class ConversationInput(BaseModel):
    conversation_id: Optional[str] = None
    channel: ConversationChannel
    product_type: Optional[str] = None  # e.g. "CreditCard", "ULIP", "BNPL"
    raw_transcript: str
    occurred_at: datetime
    agent_id: str
    region: str

class DisclosureCheckResult(BaseModel):
    rule_id: str
    description: str
    mentioned: bool
    evidence_snippet: Optional[str] = None

class RiskFlag(BaseModel):
    id: str
    message: str
    snippet: str
    severity: int  # 1–10

# We'll make this a SQLModel too for persistence, or just keep it Pydantic and have a separate DB model?
# The request said "Use SQLModel or SQLAlchemy ... to persist ConversationAnalysisResult."
# I'll define a SQLModel version or mixin. For simplicity, let's make a DB model that stores the JSON of complex fields, 
# or normalized tables. Given the complexity of lists, storing as JSON in a text field is often easier for MVP unless full relational is needed.
# Let's try to make it flattened or use Pydantic's automatic JSON serialization if using SQLModel with proper types (requires some setup for list[model]).
# For now, I'll define the Pydantic model for API and a similar SQLModel for DB.

class ConversationAnalysisResult(BaseModel):
    conversation_id: str
    product_type: str
    risk_level: RiskLevel
    risk_score: int
    disclosures: List[DisclosureCheckResult]
    risk_flags: List[RiskFlag]
    compliance_summary: str
    coaching_summary: str
    analyzed_at: datetime
    analyzed_by_agent_name: str
