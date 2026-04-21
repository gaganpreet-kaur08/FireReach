import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Megaphone, History, Settings } from 'lucide-react';

export default function Sidebar() {
  return (
    <div className="sidebar">
      <div className="sidebar-logo">
        <span>🔥 FireReach</span>
      </div>
      
      <nav style={{ display: 'flex', flexDirection: 'column', flex: 1 }}>
        <NavLink to="/dashboard" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
          <LayoutDashboard size={20} />
          Dashboard
        </NavLink>
        <NavLink to="/campaigns" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
          <Megaphone size={20} />
          Campaigns
        </NavLink>
        <NavLink to="/history" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
          <History size={20} />
          History
        </NavLink>
        
        <div style={{ flex: 1 }}></div>
        
        <a href="#" className="nav-link" onClick={e => e.preventDefault()}>
          <Settings size={20} />
          Settings
        </a>
      </nav>
    </div>
  );
}
