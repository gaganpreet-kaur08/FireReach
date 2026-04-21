import { Search, Bell, User } from 'lucide-react';

export default function TopNav() {
  return (
    <div className="topnav">
      <div className="search-bar">
        <Search size={18} color="var(--text-muted)" />
        <input type="text" placeholder="Search campaigns, contacts..." />
      </div>
      
      <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
        <button className="btn btn-secondary" style={{ padding: '0.5rem', borderRadius: '50%' }}>
          <Bell size={18} />
        </button>
        <button className="btn btn-secondary" style={{ padding: '0.5rem', borderRadius: '50%' }}>
          <User size={18} />
        </button>
      </div>
    </div>
  );
}
