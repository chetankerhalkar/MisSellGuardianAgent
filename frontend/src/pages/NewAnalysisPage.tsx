import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { analyzeConversation } from '../api';
import type { ConversationChannel } from '../types';

const NewAnalysisPage: React.FC = () => {
    const navigate = useNavigate();
    const [loading, setLoading] = useState(false);

    const [formData, setFormData] = useState({
        conversationId: `CONV-${Math.floor(Math.random() * 10000)}`,
        channel: 'Voice' as ConversationChannel,
        productType: '',
        agentId: '',
        region: 'US',
        rawTranscript: ''
    });

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setLoading(true);
        try {
            const result = await analyzeConversation({
                conversationId: formData.conversationId,
                channel: formData.channel,
                productType: formData.productType || undefined,
                agentId: formData.agentId,
                region: formData.region,
                rawTranscript: formData.rawTranscript
            });
            navigate(`/conversations/${result.conversation_id}`);
        } catch (err) {
            console.error(err);
            alert('Analysis failed. check console.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="p-8 max-w-3xl mx-auto">
            <h1 className="text-3xl font-bold text-gray-900 mb-6">New Conversation Analysis</h1>

            <form onSubmit={handleSubmit} className="space-y-6 bg-white shadow rounded-lg p-6">
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Conversation ID</label>
                        <input
                            type="text"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 shadow-sm focus:border-blue-500 focus:outline-none"
                            value={formData.conversationId}
                            onChange={e => setFormData({ ...formData, conversationId: e.target.value })}
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Channel</label>
                        <select
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 shadow-sm"
                            value={formData.channel}
                            onChange={e => setFormData({ ...formData, channel: e.target.value as ConversationChannel })}
                        >
                            <option value="Voice">Voice</option>
                            <option value="Chat">Chat</option>
                            <option value="Email">Email</option>
                        </select>
                    </div>

                    <div>
                        <label className="block text-sm font-medium text-gray-700">Product Type (Optional, auto-detected if empty)</label>
                        <input
                            type="text"
                            placeholder="e.g. CreditCard"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 shadow-sm"
                            value={formData.productType}
                            onChange={e => setFormData({ ...formData, productType: e.target.value })}
                        />
                    </div>

                    <div>
                        <label className="block text-sm font-medium text-gray-700">Agent ID</label>
                        <input
                            type="text"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 shadow-sm"
                            value={formData.agentId}
                            onChange={e => setFormData({ ...formData, agentId: e.target.value })}
                            required
                        />
                    </div>
                </div>

                <div>
                    <label className="block text-sm font-medium text-gray-700">Transcript</label>
                    <textarea
                        rows={10}
                        className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 shadow-sm"
                        value={formData.rawTranscript}
                        onChange={e => setFormData({ ...formData, rawTranscript: e.target.value })}
                        required
                        placeholder="Paste the conversation transcript here..."
                    />
                </div>

                <div className="flex justify-end">
                    <button
                        type="submit"
                        disabled={loading}
                        className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700 disabled:opacity-50"
                    >
                        {loading ? 'Analyzing...' : 'Analyze Conversation'}
                    </button>
                </div>
            </form>
        </div>
    );
};

export default NewAnalysisPage;
