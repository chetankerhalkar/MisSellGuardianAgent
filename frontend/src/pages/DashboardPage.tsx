import React, { useEffect, useState } from 'react';
import { getConversations } from '../api';
import type { ConversationAnalysisResult, RiskLevel } from '../types';
import { Link } from 'react-router-dom';

const DashboardPage: React.FC = () => {
    const [conversations, setConversations] = useState<ConversationAnalysisResult[]>([]);
    const [loading, setLoading] = useState(true);
    const [filterRisk, setFilterRisk] = useState<RiskLevel | ''>('');

    useEffect(() => {
        fetchData();
    }, [filterRisk]);

    const fetchData = async () => {
        setLoading(true);
        try {
            const data = await getConversations(filterRisk as RiskLevel || undefined);
            setConversations(data);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    };

    const getRiskColor = (level: RiskLevel) => {
        switch (level) {
            case 'Low': return 'bg-green-100 text-green-800';
            case 'Medium': return 'bg-yellow-100 text-yellow-800';
            case 'High': return 'bg-red-100 text-red-800';
            default: return 'bg-gray-100 text-gray-800';
        }
    };

    return (
        <div className="p-8">
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
                <Link to="/analyze" className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
                    New Analysis
                </Link>
            </div>

            <div className="mb-6 flex gap-4">
                <select
                    className="border border-gray-300 rounded px-3 py-2"
                    value={filterRisk}
                    onChange={(e) => setFilterRisk(e.target.value as RiskLevel | '')}
                >
                    <option value="">All Risk Levels</option>
                    <option value="Low">Low</option>
                    <option value="Medium">Medium</option>
                    <option value="High">High</option>
                </select>
            </div>

            {loading ? (
                <div>Loading...</div>
            ) : (
                <div className="overflow-x-auto bg-white shadow rounded-lg">
                    <table className="min-w-full divide-y divide-gray-200">
                        <thead className="bg-gray-50">
                            <tr>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Analyzed At</th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Product</th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Risk Level</th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Score</th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
                            </tr>
                        </thead>
                        <tbody className="bg-white divide-y divide-gray-200">
                            {conversations.map((conv) => (
                                <tr key={conv.conversation_id + conv.analyzed_at}>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {new Date(conv.analyzed_at).toLocaleString()}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                                        {conv.product_type}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${getRiskColor(conv.risk_level)}`}>
                                            {conv.risk_level}
                                        </span>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {conv.risk_score}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                                        <Link to={`/conversations/${conv.conversation_id}`} className="text-blue-600 hover:text-blue-900">
                                            View
                                        </Link>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                    {conversations.length === 0 && <div className="p-6 text-center text-gray-500">No conversations found.</div>}
                </div>
            )}
        </div>
    );
};

export default DashboardPage;
