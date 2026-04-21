import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus } from 'lucide-react';

export default function Campaigns() {
  const [campaigns, setCampaigns] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    fetch('http://localhost:8000/api/campaigns/')
      .then(res => res.json())
      .then(data => setCampaigns(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h2>My Campaigns</h2>
        <button className="btn btn-primary" onClick={() => navigate('/campaigns/new')}>
          <Plus size={18} /> New Campaign
        </button>
      </div>

      <div className="grid-cards">
        {campaigns.length === 0 ? (
          <div className="glass-panel" style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '3rem' }}>
            <p style={{ color: 'var(--text-muted)' }}>No campaigns found. Start by creating one!</p>
          </div>
        ) : (
          campaigns.map(camp => (
            <div key={camp.id} className="glass-panel selectable-card" onClick={() => navigate(`/campaigns/new?id=${camp.id}`)}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1rem' }}>
                <span className="badge badge-med">{camp.status}</span>
                <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                  {new Date(camp.updated_at).toLocaleDateString()}
                </span>
              </div>
              <p style={{ fontSize: '0.9rem', marginBottom: '1rem', lineHeight: '1.5' }}>
                <strong>ICP:</strong> {camp.icp.substring(0, 80)}...
              </p>
              <div style={{ display: 'flex', gap: '1rem', fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                <span>{camp.companies?.length || 0} Companies</span>
                <span>{camp.contacts?.length || 0} Contacts</span>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
