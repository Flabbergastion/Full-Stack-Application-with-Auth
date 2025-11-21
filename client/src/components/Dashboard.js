import React, { useState, useEffect } from 'react';
import './Dashboard.css';

function Dashboard({ user }) {
  const [stats, setStats] = useState({
    totalTasks: 0,
    completedTasks: 0,
    pendingTasks: 0,
    categories: 0,
  });
  const [recentTasks, setRecentTasks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      // Fetch tasks
      const tasksResponse = await fetch('/api/tasks', {
        credentials: 'include',
      });
      
      // Fetch categories
      const categoriesResponse = await fetch('/api/categories', {
        credentials: 'include',
      });

      if (tasksResponse.ok && categoriesResponse.ok) {
        const tasks = await tasksResponse.json();
        const categories = await categoriesResponse.json();

        // Calculate stats
        const completedTasks = tasks.filter(task => task.completed).length;
        const pendingTasks = tasks.filter(task => !task.completed).length;

        setStats({
          totalTasks: tasks.length,
          completedTasks,
          pendingTasks,
          categories: categories.length,
        });

        // Get recent tasks (last 5)
        const sortedTasks = tasks.sort((a, b) => 
          new Date(b.created_at) - new Date(a.created_at)
        );
        setRecentTasks(sortedTasks.slice(0, 5));
      }
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Welcome back, {user.username}! 👋</h1>
        <p>Here's an overview of your tasks</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card card">
          <div className="stat-icon">📊</div>
          <div className="stat-content">
            <h3>Total Tasks</h3>
            <p className="stat-number">{stats.totalTasks}</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon">✅</div>
          <div className="stat-content">
            <h3>Completed</h3>
            <p className="stat-number">{stats.completedTasks}</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon">⏳</div>
          <div className="stat-content">
            <h3>Pending</h3>
            <p className="stat-number">{stats.pendingTasks}</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon">🏷️</div>
          <div className="stat-content">
            <h3>Categories</h3>
            <p className="stat-number">{stats.categories}</p>
          </div>
        </div>
      </div>

      <div className="card">
        <h2>Recent Tasks</h2>
        {recentTasks.length === 0 ? (
          <p className="empty-message">No tasks yet. Create your first task!</p>
        ) : (
          <div className="recent-tasks-list">
            {recentTasks.map(task => (
              <div key={task.id} className="recent-task-item">
                <div className="task-checkbox">
                  {task.completed ? '✅' : '⬜'}
                </div>
                <div className="task-details">
                  <h4 className={task.completed ? 'completed' : ''}>{task.title}</h4>
                  {task.description && <p>{task.description}</p>}
                  {task.due_date && (
                    <span className="task-date">Due: {task.due_date}</span>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
