import React, { useState, useEffect } from 'react';
import TaskCreator from './components/TaskCreator';
import TaskResult from './components/TaskResult';

function App() {
  const [currentTaskId, setCurrentTaskId] = useState(null);
  const [colonyStatus, setColonyStatus] = useState(null);
  const [healthStatus, setHealthStatus] = useState(null);

  useEffect(() => {
    // Fetch colony status
    const fetchStatus = async () => {
      try {
        const response = await fetch('/colony/status');
        if (response.ok) {
          const data = await response.json();
          setColonyStatus(data);
        }
      } catch (err) {
        console.error('Error fetching colony status:', err);
      }
    };

    // Fetch health status
    const fetchHealth = async () => {
      try {
        const response = await fetch('/health');
        if (response.ok) {
          const data = await response.json();
          setHealthStatus(data);
        }
      } catch (err) {
        console.error('Error fetching health status:', err);
      }
    };

    fetchStatus();
    fetchHealth();

    // Refresh every 10 seconds
    const interval = setInterval(() => {
      fetchStatus();
      fetchHealth();
    }, 10000);

    return () => clearInterval(interval);
  }, []);

  const handleTaskCreated = (taskData) => {
    setCurrentTaskId(taskData.task_id);
  };

  return (
    <div className="min-h-screen bg-slate-950">
      {/* Header */}
      <header className="bg-gradient-to-r from-slate-900 to-slate-800 border-b border-slate-700 shadow-xl">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="text-4xl">🏢</div>
              <div>
                <h1 className="text-3xl font-bold text-white">GEB Enterprise Colony</h1>
                <p className="text-slate-400 text-sm">Sistema Multiagente para Desarrollo de Software</p>
              </div>
            </div>
            {healthStatus && (
              <div className="flex items-center space-x-4">
                <div className="text-right">
                  <p className="text-sm text-slate-400">Agentes Activos</p>
                  <p className="text-2xl font-bold text-green-400">{healthStatus.agents_count}</p>
                </div>
                <div className="text-right">
                  <p className="text-sm text-slate-400">Tareas</p>
                  <p className="text-2xl font-bold text-blue-400">{healthStatus.tasks_count}</p>
                </div>
                <div className="w-3 h-3 bg-green-500 rounded-full animate-pulse"></div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 gap-6">
          {/* Task Creator */}
          <TaskCreator onTaskCreated={handleTaskCreated} />

          {/* Task Result */}
          {currentTaskId && (
            <div className="animate-fadeIn">
              <TaskResult taskId={currentTaskId} />
            </div>
          )}

          {/* Colony Status */}
          {colonyStatus && (
            <div className="bg-slate-900 rounded-lg shadow-xl p-6 border border-slate-800">
              <h2 className="text-xl font-bold text-slate-100 mb-4 flex items-center">
                <span className="text-2xl mr-2">📊</span>
                Estado de la Colonia
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-slate-800 p-4 rounded-lg border border-slate-700">
                  <p className="text-sm text-slate-400 mb-1">Total de Agentes</p>
                  <p className="text-2xl font-bold text-blue-400">{colonyStatus.total_agents}</p>
                </div>
                <div className="bg-slate-800 p-4 rounded-lg border border-slate-700">
                  <p className="text-sm text-slate-400 mb-1">Tareas Completadas</p>
                  <p className="text-2xl font-bold text-green-400">{colonyStatus.completed_tasks || 0}</p>
                </div>
                <div className="bg-slate-800 p-4 rounded-lg border border-slate-700">
                  <p className="text-sm text-slate-400 mb-1">Uptime</p>
                  <p className="text-2xl font-bold text-purple-400">
                    {healthStatus ? `${Math.floor(healthStatus.uptime_seconds / 60)}m` : 'N/A'}
                  </p>
                </div>
              </div>
            </div>
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-slate-900 border-t border-slate-800 mt-12">
        <div className="container mx-auto px-4 py-6">
          <p className="text-center text-slate-500 text-sm">
            GEB Enterprise Colony v1.0.0 | Powered by FastAPI + React + Tailwind CSS
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
