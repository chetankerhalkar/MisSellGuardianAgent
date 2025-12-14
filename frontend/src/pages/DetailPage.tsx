import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { getConversationById } from '../api';
import type { ConversationAnalysisResult } from '../types';

const DetailPage: React.FC = () => {
    const { id } = useParams<{ id: string }>();
    const [data, setData] = useState<ConversationAnalysisResult | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        if (id) {
            getConversationById(id)
                .then(setData)
                .catch(console.error)
                .finally(() => setLoading(false));
        }
    }, [id]);

    if (loading) return <div className="p-8">Loading...</div>;
    if (!data) return <div className="p-8">Conversation not found.</div>;

    return (
        <div className="p-8 max-w-7xl mx-auto space-y-6">
            <Link to="/" className="text-blue-600 hover:underline mb-4 inline-block">&larr; Back to Dashboard</Link>

            <div className="bg-white shadow rounded-lg p-6">
                <div className="flex justify-between items-start">
                    <div>
                        <h1 className="text-2xl font-bold text-gray-900">Analysis Result</h1>
                        <p className="text-gray-500">Conversation ID: {data.conversation_id}</p>
                        <p className="text-gray-500">Product: {data.product_type} | Agent: {data.analyzed_by_agent_name}</p>
                    </div>
                    <div className="text-right">
                        <div className="text-sm text-gray-500">Risk Score</div>
                        <div className="text-3xl font-bold">{data.risk_score}/100</div>
                        <div className={`mt-1 inline-block px-3 py-1 rounded-full text-sm font-bold ${data.risk_level === 'High' ? 'bg-red-100 text-red-800' :
                            data.risk_level === 'Medium' ? 'bg-yellow-100 text-yellow-800' :
                                'bg-green-100 text-green-800'
                            }`}>
                            {data.risk_level} Risk
                        </div>
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* Compliance Summary */}
                <div className="bg-white shadow rounded-lg p-6">
                    <h2 className="text-xl font-semibold mb-4 text-gray-800">Compliance Summary</h2>
                    <p className="text-gray-700 whitespace-pre-wrap">{data.compliance_summary}</p>
                </div>

                {/* Coaching Summary */}
                <div className="bg-white shadow rounded-lg p-6 border-l-4 border-blue-500">
                    <h2 className="text-xl font-semibold mb-4 text-gray-800">Coaching Feedback</h2>
                    <p className="text-gray-700 whitespace-pre-wrap">{data.coaching_summary}</p>
                </div>
            </div>

            {/* Disclosures */}
            <div className="bg-white shadow rounded-lg p-6">
                <h2 className="text-xl font-semibold mb-4 text-gray-800">Disclosure Checklist</h2>
                <div className="space-y-4">
                    {data.disclosures.map((d, idx) => (
                        <div key={idx} className={`p-4 rounded border ${d.mentioned ? 'border-green-200 bg-green-50' : 'border-red-200 bg-red-50'}`}>
                            <div className="flex items-center">
                                <span className="text-2xl mr-3">{d.mentioned ? '✅' : '❌'}</span>
                                <div>
                                    <h3 className="font-medium text-gray-900">{d.description}</h3>
                                    {d.evidence_snippet && (
                                        <p className="text-sm text-gray-600 mt-1 italic">"{d.evidence_snippet}"</p>
                                    )}
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            {/* Risk Flags */}
            {data.risk_flags.length > 0 && (
                <div className="bg-white shadow rounded-lg p-6">
                    <h2 className="text-xl font-semibold mb-4 text-gray-800">Risk Flags</h2>
                    <div className="space-y-4">
                        {data.risk_flags.map((flag, idx) => (
                            <div key={idx} className="p-4 rounded border border-red-200 bg-red-50">
                                <div className="flex justify-between">
                                    <h3 className="font-medium text-red-800">{flag.message}</h3>
                                    <span className="text-xs font-bold bg-red-200 text-red-800 px-2 py-1 rounded">Severity: {flag.severity}</span>
                                </div>
                                <p className="text-sm text-gray-700 mt-2 italic">"{flag.snippet}"</p>
                            </div>
                        ))}
                    </div>
                </div>
            )}

        </div>
    );
};

export default DetailPage;
