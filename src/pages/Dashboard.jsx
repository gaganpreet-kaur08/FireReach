import { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { Activity, Mail, Target, Users } from 'lucide-react';

export default function Dashboard() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/dashboard/stats')
      .then(res => res.json())
      .then(data => setStats(data))
      .catch(err => console.error(err));
  }, []);

  const chartData = [
    { name: 'Mon', emails: 4 },
    { name: 'Tue', emails: 7 },
    { name: 'Wed', emails: 5 },
    { name: 'Thu', emails: 10 },
    { name: 'Fri', emails: 8 },
  ];

  if (!stats) return <div style={{ padding: '2rem' }}>Loading Dashboard...</div>;

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h2>Dashboard Overview</h2>
      </div>

      <div className="grid-cards" style={{ marginBottom: '2rem' }}>
        <div className="glass-panel stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span className="stat-title">Companies Found</span>
            <Target size={20} color="var(--primary)" />
          </div>
          <span className="stat-value">{stats.total_companies_found}</span>
        </div>
        
        <div className="glass-panel stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span className="stat-title">Emails Generated</span>
            <Activity size={20} color="var(--warning)" />
          </div>
          <span className="stat-value">{stats.total_emails_generated}</span>
        </div>

        <div className="glass-panel stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span className="stat-title">Emails Sent</span>
            <Mail size={20} color="var(--success)" />
          </div>
          <span className="stat-value">{stats.total_emails_sent}</span>
        </div>

        <div className="glass-panel stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span className="stat-title">Conversion Rate</span>
            <Users size={20} color="var(--secondary)" />
          </div>
          <span className="stat-value">{stats.conversion_rate.toFixed(1)}%</span>
        </div>
      </div>

      <div className="glass-panel" style={{ height: '350px' }}>
        <h3 style={{ marginBottom: '1.5rem', color: 'var(--text-muted)' }}>Recent Activity</h3>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData}>
            <XAxis dataKey="name" stroke="var(--text-muted)" />
            <YAxis stroke="var(--text-muted)" />
            <Tooltip contentStyle={{ backgroundColor: 'var(--bg-panel)', border: '1px solid var(--border)' }} />
            <Bar dataKey="emails" fill="url(#colorUv)" radius={[4, 4, 0, 0]} />
            <defs>
              <linearGradient id="colorUv" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="var(--primary)" stopOpacity={0.8}/>
                <stop offset="95%" stopColor="var(--secondary)" stopOpacity={0.8}/>
              </linearGradient>
            </defs>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
