export type ConversationChannel = 'Voice' | 'Chat' | 'Email';
export type RiskLevel = 'Low' | 'Medium' | 'High';

export interface ConversationInput {
    conversationId?: string; // Optional on input, generated or passed
    channel: ConversationChannel;
    productType?: string;
    rawTranscript: string;
    occurredAt?: string; // ISO string
    agentId: string;
    region: string;
}

export interface DisclosureCheckResult {
    rule_id?: string;
    description: string;
    mentioned: boolean;
    evidence_snippet?: string;
}

export interface RiskFlag {
    id?: string;
    message: string;
    snippet: string;
    severity: number;
}

export interface ConversationAnalysisResult {
    conversation_id: string;
    product_type: string;
    risk_level: RiskLevel;
    risk_score: number;
    disclosures: DisclosureCheckResult[];
    risk_flags: RiskFlag[];
    compliance_summary: string;
    coaching_summary: string;
    analyzed_at: string;
    analyzed_by_agent_name: string;
}
