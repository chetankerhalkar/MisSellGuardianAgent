import axios from 'axios';
import type { ConversationAnalysisResult, ConversationInput, RiskLevel } from './types';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
    baseURL: API_BASE_URL,
});

export const getConversations = async (
    riskLevel?: RiskLevel,
    productType?: string
): Promise<ConversationAnalysisResult[]> => {
    const params: any = {};
    if (riskLevel) params.risk_level = riskLevel;
    if (productType) params.product_type = productType;

    const response = await api.get<ConversationAnalysisResult[]>('/conversations', { params });
    return response.data;
};

export const getConversationById = async (id: string): Promise<ConversationAnalysisResult> => {
    const response = await api.get<ConversationAnalysisResult>(`/conversations/${id}`);
    return response.data;
};

export const analyzeConversation = async (input: ConversationInput): Promise<ConversationAnalysisResult> => {
    // Map frontend camelCase to backend snake_case if needed or ensure types match.
    // The backend Pydantic model uses snake_case fields for JSON by default unless aliased.
    // Let's ensure we send snake_case to match backend Expectation if pure Pydantic is used.

    // Actually, Pydantic (v2) expects keys to match field names by default.
    // Our ConversationInput in python:
    // channel, product_type, raw_transcript, occurred_at, agent_id, region

    const payload = {
        conversation_id: input.conversationId || undefined,
        channel: input.channel,
        product_type: input.productType,
        raw_transcript: input.rawTranscript,
        occurred_at: input.occurredAt || new Date().toISOString(),
        agent_id: input.agentId,
        region: input.region
    };

    const response = await api.post<ConversationAnalysisResult>('/conversations/analyze', payload);
    return response.data;
};
