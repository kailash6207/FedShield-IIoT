import React, { useState, useEffect } from 'react';

export default function Dashboard() {
  const [nodes, setNodes] = useState([]);
  const [status, setStatus] = useState('Idle');

  useEffect(() => {
    // Fetch aggregated data from backend
    const interval = setInterval(() => {
      // Simulate real-time monitoring
      setStatus('Syncing...');
    }, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="p-8 bg-slate-950 text-white min-h-screen">
      <h1 className="text-3xl font-bold mb-4">IIoT Federated Dashboard</h1>
      <div className="grid grid-cols-4 gap-4">
        <div className="bg-slate-900 p-4 rounded">Status: {status}</div>
      </div>
    </div>
  );
}