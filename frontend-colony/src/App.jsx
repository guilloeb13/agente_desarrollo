import { useState } from 'react';
import TaskCreator from './components/TaskCreator';
import TaskResult from './components/TaskResult';

function App() {
  const [currentTaskId, setCurrentTaskId] = useState(null);
  const [taskHistory, setTaskHistory] = useState([]);

  const handleTaskCreated = (task) => {
    setCurrentTaskId(task.task_id);
    setTaskHistory(prev => [task, ...prev]);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      {/* Header */}
      <header className="border-b border-slate-800 bg-slate-900/50 backdrop-blur-sm sticky top-0 z-50">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="text-4xl">🏢</div>
              <div>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
                  GEB-EnterpriseDevColony
                </h1>
                <p className="text-sm text-slate-400 mt-1">
                  Sistema Multiagente Empresarial
                </p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <div className="px-4 py-2 bg-emerald-900/30 border border-emerald-700 rounded-lg">
                <span className="text-emerald-400 font-semibold">16 Agentes Activos</span>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto space-y-8">
          {/* Task Creator */}
          <TaskCreator onTaskCreated={handleTaskCreated} />

          {/* Task Result */}
          {currentTaskId && (
            <TaskResult taskId={currentTaskId} />
          )}

          {/* Task History */}
          {taskHistory.length > 0 && (
            <div className="bg-slate-900 rounded-lg border border-slate-700 p-6">
              <h2 className="text-xl font-bold text-slate-100 mb-4 flex items-center">
                <span className="text-2xl mr-3">📜</span>
                Historial de Tareas ({taskHistory.length})
              </h2>
              <div className="space-y-2">
                {taskHistory.map((task, index) => (
                  <button
                    key={task.task_id}
                    onClick={() => setCurrentTaskId(task.task_id)}
                    className={`
                      w-full text-left p-4 rounded-lg border transition-all
                      ${currentTaskId === task.task_id
                        ? 'border-blue-500 bg-blue-900/20'
                        : 'border-slate-700 bg-slate-800/50 hover:border-slate-600'
                      }
                    `}
                  >
                    <div className="flex items-center justify-between">
                      <div className="flex-1">
                        <p className="text-slate-200 font-medium mb-1">
                          {task.description.substring(0, 80)}
                          {task.description.length > 80 && '...'}
                        </p>
                        <div className="flex items-center space-x-3 text-sm text-slate-400">
                          <span className="font-mono">{task.task_id.substring(0, 8)}</span>
                          <span>•</span>
                          <span className="capitalize">{task.task_type}</span>
                          <span>•</span>
                          <span>{task.subtasks.length} agentes</span>
                        </div>
                      </div>
                      {currentTaskId === task.task_id && (
                        <svg className="w-5 h-5 text-blue-500" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-800 mt-16 py-8">
        <div className="container mx-auto px-4 text-center text-slate-500 text-sm">
          <p>GEB-EnterpriseDevColony v1.0.0 - Sistema Multiagente para Desarrollo Enterprise</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
