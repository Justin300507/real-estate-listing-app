import React, { useEffect, useState } from 'react';
import API from '../api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { ShoppingCart, TrendingUp } from 'lucide-react';

const Dashboard = ({ dark, setDark, onLogout }) => {
  const [stats, setStats] = useState({});
  const [loading, setLoading] = useState(true);
  const [slowLoad, setSlowLoad] = useState(false);

  const fetchStats = async () => {
    for (let attempt = 1; attempt <= 3; attempt++) {
      try {
        setLoading(true);
        const res = await API.get('/stats/summary');
        setStats(res.data);
        setLoading(false);
        return;
      } catch (err) {
        setSlowLoad(true);
        if (attempt < 3) await new Promise(r => setTimeout(r, 15000));
      }
    }
    setLoading(false);
  };

  useEffect(() => {
    fetchStats();
  }, []);

  return (
    <div className="animate-fade-in-up flex flex-col space-y-10">
      <header className="flex justify-between items-center">
        <h1 className="text-4xl font-black tracking-tight">Dashboard</h1>
        <button onClick={onLogout} className="text-slate-500 hover:text-slate-700">Log out</button>
      </header>
      {loading ? (
        <div className="space-y-3">
          {[...Array(4)].map((_, i) => (
            <div key={i} className="skeleton h-16" />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="py-6 border-b border-slate-200 dark:border-slate-800 border-t-2 border-t-transparent hover:border-t-rose-500 transition-colors duration-200 backdrop-blur-xl ring-1 ring-black/5 hover:-translate-y-0.5">
            <div className="gradient stat_icon_bg badge"><ShoppingCart /></div>
            <h2 className="text-lg font-semibold">Total Sales</h2>
            <p className="text-5xl font-black tracking-tight">{stats.totalSales || 0}</p>
            <span className="text-xs text-rose-600 mt-1">+{stats.salesChange || 0}% this week</span>
          </div>
          <div className="py-6 border-b border-slate-200 dark:border-slate-800 border-t-2 border-t-transparent hover:border-t-rose-500 transition-colors duration-200 backdrop-blur-xl ring-1 ring-black/5 hover:-translate-y-0.5">
            <div className="gradient stat_icon_bg badge"><TrendingUp /></div>
            <h2 className="text-lg font-semibold">Total Users</h2>
            <p className="text-5xl font-black tracking-tight">{stats.totalUsers || 0}</p>
          </div>
          <div className="py-6 border-b border-slate-200 dark:border-slate-800 border-t-2 border-t-transparent hover:border-t-rose-500 transition-colors duration-200 backdrop-blur-xl ring-1 ring-black/5 hover:-translate-y-0.5">
            <div className="gradient stat_icon_bg badge"><ShoppingCart /></div>
            <h2 className="text-lg font-semibold">New Orders</h2>
            <p className="text-5xl font-black tracking-tight">{stats.newOrders || 0}</p>
          </div>
          <div className="py-6 border-b border-slate-200 dark:border-slate-800 border-t-2 border-t-transparent hover:border-t-rose-500 transition-colors duration-200 backdrop-blur-xl ring-1 ring-black/5 hover:-translate-y-0.5">
            <div className="gradient stat_icon_bg badge"><TrendingUp /></div>
            <h2 className="text-lg font-semibold">Total Revenue</h2>
            <p className="text-5xl font-black tracking-tight">${stats.totalRevenue || 0}</p>
          </div>
        </div>
      )}
      <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-5">
        <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Sales Overview</h3>
        <ResponsiveContainer width="100%" height={240}>
          <BarChart data={stats.salesData || []}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="value" fill="#f43f5e" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default Dashboard;