import { useState, useEffect } from 'react';
import { Download } from 'lucide-react';

export default function History() {
  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://localhost:8000/api/export')
      .then(res => res.json())
      .then(data => {
        setRecords(data.export_data || []);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });
  }, []);

  const handleExport = () => {
    window.open('http://localhost:8000/api/export', '_blank');
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h2>Outreach History</h2>
        <button className="btn btn-secondary" onClick={handleExport}>
          <Download size={18} /> Export CSV
        </button>
      </div>

      <div className="glass-panel table-container">
        {loading ? (
          <p>Loading...</p>
        ) : records.length === 0 ? (
          <p style={{ textAlign: 'center', color: 'var(--text-muted)' }}>No history found.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Date</th>
                <th>Company</th>
                <th>Contact</th>
                <th>Intent</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {records.map((r, i) => (
                <tr key={i}>
                  <td style={{ color: 'var(--text-muted)' }}>{r.date ? new Date(r.date).toLocaleDateString() : 'N/A'}</td>
                  <td>{r.company}</td>
                  <td>{r.contact}</td>
                  <td>
                    <span className={`badge ${parseInt(r.intent_score) > 75 ? 'badge-high' : 'badge-med'}`}>
                      {r.intent_score}
                    </span>
                  </td>
                  <td>
                    <span className={`badge ${r.status.includes('sent') ? 'badge-high' : 'badge-low'}`}>
                      {r.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
