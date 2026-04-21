import { useState, useEffect } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';

export default function Wizard() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const campaignId = searchParams.get('id');
  
  const [step, setStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [campaign, setCampaign] = useState(null);
  
  // State for forms
  const [icp, setIcp] = useState('');
  const [subject, setSubject] = useState('');
  const [body, setBody] = useState('');

  useEffect(() => {
    if (campaignId) {
      fetch(`http://localhost:8000/api/campaigns/${campaignId}`)
        .then(res => res.json())
        .then(data => {
          setCampaign(data);
          setIcp(data.icp);
          if (data.email_body) {
            setSubject(data.email_subject || '');
            setBody(data.email_body || '');
            setStep(4);
          } else if (data.selected_contact || data.contacts.length > 0) {
            setStep(3);
          } else if (data.selected_company || data.companies.length > 0) {
            setStep(2);
          }
        });
    }
  }, [campaignId]);

  const updateCampaign = async (updates) => {
    if (!campaignId) return;
    const res = await fetch(`http://localhost:8000/api/campaigns/${campaignId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(updates)
    });
    const data = await res.json();
    setCampaign(data);
    return data;
  };

  const handleDiscoverCompanies = async () => {
    setLoading(true);
    try {
      let cid = campaignId;
      if (!cid) {
        // Create campaign
        const res = await fetch('http://localhost:8000/api/campaigns/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ icp })
        });
        const data = await res.json();
        cid = data.id;
        setCampaign(data);
        // Update URL without reload
        navigate(`/campaigns/new?id=${cid}`, { replace: true });
      }

      // Find companies
      const res2 = await fetch('http://localhost:8000/api/find_companies', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ icp })
      });
      const data2 = await res2.json();
      const sorted = data2.companies.sort((a,b) => b.intent_score - a.intent_score);
      
      await updateCampaign({ companies: sorted, status: 'companies_found' });
      setStep(2);
    } catch(e) {
      alert("Error: " + e.message);
    }
    setLoading(false);
  };

  const handleSelectCompany = async (comp) => {
    await updateCampaign({ selected_company: comp });
  };

  const handleFindContacts = async () => {
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/api/find_contacts', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          icp: campaign.icp,
          company_name: campaign.selected_company.company,
          company_news: campaign.selected_company.news
        })
      });
      const data = await res.json();
      await updateCampaign({ contacts: data.contacts, status: 'contacts_found' });
      setStep(3);
    } catch(e) {
      alert("Error: " + e.message);
    }
    setLoading(false);
  };

  const handleSelectContact = async (contact) => {
    await updateCampaign({ selected_contact: contact });
  };

  const handleDraftPitch = async () => {
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/api/generate_email', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          icp: campaign.icp,
          company_name: campaign.selected_company.company,
          company_news: campaign.selected_company.news,
          contact_name: campaign.selected_contact.name,
          contact_role: campaign.selected_contact.role
        })
      });
      const data = await res.json();
      setSubject(data.email_preview.subject);
      setBody(data.email_preview.message);
      
      await updateCampaign({ 
        email_subject: data.email_preview.subject, 
        email_body: data.email_preview.message,
        status: 'email_generated'
      });
      
      setStep(4);
    } catch(e) {
      alert("Error: " + e.message);
    }
    setLoading(false);
  };

  const handleSendAction = async (decision) => {
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/api/send_email', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          decision: decision,
          icp: campaign.icp,
          company: campaign.selected_company.company,
          contact_name: campaign.selected_contact.name,
          contact_role: campaign.selected_contact.role,
          email: campaign.selected_contact.email_guess,
          subject: subject,
          message: body,
          intent_score: campaign.selected_company.intent_score,
          intent_label: campaign.selected_company.intent_label
        })
      });
      const data = await res.json();
      await updateCampaign({ status: data.db_record.status });
      alert("Action Completed: " + data.db_record.status);
      navigate('/history');
    } catch(e) {
      alert("Error: " + e.message);
    }
    setLoading(false);
  };

  return (
    <div style={{ maxWidth: '900px', margin: '0 auto' }}>
      <div className="wizard-progress">
        {[1, 2, 3, 4].map(s => (
          <div key={s} className={`wizard-step ${step >= s ? 'active' : ''}`}>
            <div className={`step-circle ${step >= s ? 'active' : ''}`}>{s}</div>
            <span>
              {s === 1 ? 'ICP' : s === 2 ? 'Company' : s === 3 ? 'Contact' : 'Outreach'}
            </span>
          </div>
        ))}
      </div>

      {step === 1 && (
        <div className="glass-panel">
          <h2>Define Your Ideal Customer Profile (ICP)</h2>
          <p className="subtitle" style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
            Our AI SDR will automatically find companies and contacts matching this profile.
          </p>
          <div className="form-group">
            <textarea 
              value={icp} 
              onChange={e => setIcp(e.target.value)}
              placeholder="e.g., B2B SaaS companies in North America with 50-500 employees..."
            />
          </div>
          <button className="btn btn-primary" onClick={handleDiscoverCompanies} disabled={!icp || loading}>
            {loading ? 'Discovering...' : 'Discover High-Intent Companies ✨'}
          </button>
        </div>
      )}

      {step === 2 && campaign && (
        <div className="glass-panel">
          <h2>Select a Target Company</h2>
          <p className="subtitle" style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
            Ranked by intent based on recent news signals.
          </p>
          
          <div className="grid-cards" style={{ marginBottom: '1.5rem' }}>
            {campaign.companies.map(comp => (
              <div 
                key={comp.company} 
                className={`selectable-card stat-card ${campaign.selected_company?.company === comp.company ? 'selected' : ''}`}
                style={{ background: 'rgba(0,0,0,0.2)', border: '1px solid var(--border)' }}
                onClick={() => handleSelectCompany(comp)}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <span style={{ fontWeight: 'bold' }}>{comp.company}</span>
                  <span className={`badge ${comp.intent_score > 75 ? 'badge-high' : 'badge-med'}`}>
                    {comp.intent_score}
                  </span>
                </div>
                <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>{comp.news}</div>
              </div>
            ))}
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <button className="btn btn-secondary" onClick={() => setStep(1)}>Back</button>
            <button className="btn btn-primary" onClick={handleFindContacts} disabled={!campaign.selected_company || loading}>
              {loading ? 'Finding...' : 'Find Contacts 🔍'}
            </button>
          </div>
        </div>
      )}

      {step === 3 && campaign && (
        <div className="glass-panel">
          <h2>Select a Decision Maker at {campaign.selected_company?.company}</h2>
          
          <div className="grid-cards" style={{ marginBottom: '1.5rem' }}>
            {campaign.contacts.map(contact => (
              <div 
                key={contact.email_guess} 
                className={`selectable-card stat-card ${campaign.selected_contact?.email_guess === contact.email_guess ? 'selected' : ''}`}
                style={{ background: 'rgba(0,0,0,0.2)', border: '1px solid var(--border)' }}
                onClick={() => handleSelectContact(contact)}
              >
                <div style={{ fontWeight: 'bold', marginBottom: '0.25rem' }}>{contact.name}</div>
                <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>{contact.role}</div>
                <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginTop: '0.5rem' }}>
                  {contact.email_guess}
                </div>
              </div>
            ))}
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <button className="btn btn-secondary" onClick={() => setStep(2)}>Back</button>
            <button className="btn btn-primary" onClick={handleDraftPitch} disabled={!campaign.selected_contact || loading}>
              {loading ? 'Drafting...' : 'Draft Pitch ✍️'}
            </button>
          </div>
        </div>
      )}

      {step === 4 && campaign && (
        <div className="glass-panel">
          <h2>Review Personalized Pitch</h2>
          <p className="subtitle" style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }}>
            To: {campaign.selected_contact?.name} ({campaign.selected_contact?.email_guess})
          </p>
          
          <div className="form-group">
            <label>Subject</label>
            <input type="text" value={subject} onChange={e => setSubject(e.target.value)} />
          </div>
          
          <div className="form-group">
            <label>Message</label>
            <textarea value={body} onChange={e => setBody(e.target.value)} style={{ height: '300px' }} />
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <button className="btn btn-secondary" onClick={() => handleSendAction('Cancel')} disabled={loading}>
              Cancel
            </button>
            <button className="btn btn-primary" onClick={() => handleSendAction('Yes')} disabled={loading}>
              {loading ? 'Sending...' : 'Approve & Send 🚀'}
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
