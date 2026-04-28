import React from 'react';

interface AIExplanationPanelProps {
  explanation: {
    decision: string;
    reasoning: string[];
    feature_weights: Record<string, string>;
  } | null;
}

const AIExplanationPanel: React.FC<AIExplanationPanelProps> = ({ explanation }) => {
  if (!explanation) return <div className="stat-label">Select a carrier for AI insights...</div>;

  return (
    <div className="professional-card" style={{ borderColor: 'var(--accent-blue)', background: 'rgba(59, 130, 246, 0.05)' }}>
      <h4 style={{ margin: '0 0 0.5rem 0', color: 'var(--accent-blue)' }}>Explainable AI (XAI)</h4>
      <div style={{ fontSize: '1rem', fontWeight: 700, marginBottom: '0.5rem' }}>{explanation.decision}</div>
      
      <div style={{ marginBottom: '1rem' }}>
        {Object.entries(explanation.feature_weights).map(([key, value]) => (
          <div key={key} style={{ marginBottom: '0.4rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.7rem', marginBottom: '2px' }}>
              <span>{key}</span>
              <span>{value}</span>
            </div>
            <div style={{ height: '4px', background: '#333', borderRadius: '2px' }}>
              <div style={{ height: '100%', width: value, background: 'var(--accent-blue)', borderRadius: '2px' }}></div>
            </div>
          </div>
        ))}
      </div>

      <div style={{ fontSize: '0.8rem', color: 'var(--text-dim)' }}>
        {explanation.reasoning.map((r, i) => <p key={i} style={{ margin: '0 0 0.4rem 0' }}>• {r}</p>)}
      </div>
    </div>
  );
};

export default AIExplanationPanel;
