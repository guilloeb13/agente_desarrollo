import { useState, useEffect } from 'react';

const TaskResult = ({ taskId }) => {
  const [taskData, setTaskData] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('summary');

  useEffect(() => {
    if (taskId) {
      fetchTaskData();
      const interval = setInterval(fetchTaskData, 3000); // Poll every 3 seconds
      return () => clearInterval(interval);
    }
  }, [taskId]);

  const fetchTaskData = async () => {
    try {
      const response = await fetch(`http://localhost:8000/colony/report/${taskId}`);
      if (!response.ok) {
        throw new Error('Error al obtener datos de la tarea');
      }
      const data = await response.json();
      setTaskData(data);
      setError(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDownload = (fileType) => {
    const url = `http://localhost:8000/colony/download/${taskId}/${fileType}`;
    window.open(url, '_blank');
  };

  if (isLoading) {
    return (
      <div className="bg-slate-900 rounded-lg border border-slate-700 p-8 flex items-center justify-center">
        <div className="text-center">
          <svg className="animate-spin h-12 w-12 text-blue-500 mx-auto mb-4" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          <p className="text-slate-400">Cargando resultado...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-900/30 border border-red-700 rounded-lg p-6">
        <h3 className="text-red-400 font-semibold mb-2">Error</h3>
        <p className="text-red-300">{error}</p>
      </div>
    );
  }

  if (!taskData) return null;

  const task = taskData.task || {};
  const result = taskData.result || {};
  const progress = task.progress || 0;
  const status = task.status || 'pending';

  // Status colors
  const statusColors = {
    pending: 'bg-gray-600',
    in_progress: 'bg-blue-600',
    completed: 'bg-green-600',
    failed: 'bg-red-600',
    blocked: 'bg-yellow-600'
  };

  const statusIcons = {
    pending: '⏳',
    in_progress: '⚙️',
    completed: '✅',
    failed: '❌',
    blocked: '⚠️'
  };

  const tabs = [
    { id: 'summary', name: 'Resumen', icon: '📊' },
    { id: 'deliverables', name: 'Entregables', icon: '📦' },
    { id: 'debug', name: 'Debug', icon: '🐛' }
  ];

  return (
    <div className="bg-slate-900 rounded-lg border border-slate-700 overflow-hidden">
      {/* Header */}
      <div className="border-b border-slate-700 p-6">
        <div className="flex items-start justify-between mb-4">
          <div className="flex-1">
            <h2 className="text-2xl font-bold text-slate-100 mb-2">
              Resultado de la Tarea
            </h2>
            <p className="text-sm text-slate-400 font-mono">ID: {taskId}</p>
          </div>
          <div className={`px-4 py-2 rounded-full ${statusColors[status]} flex items-center`}>
            <span className="text-xl mr-2">{statusIcons[status]}</span>
            <span className="text-white font-semibold capitalize">{status.replace('_', ' ')}</span>
          </div>
        </div>

        {/* Progress bar */}
        <div className="mt-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm text-slate-400">Progreso</span>
            <span className="text-sm font-semibold text-slate-300">{progress}%</span>
          </div>
          <div className="w-full bg-slate-800 rounded-full h-3 overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-blue-600 to-blue-400 transition-all duration-500 ease-out"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="border-b border-slate-700">
        <div className="flex">
          {tabs.map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`
                px-6 py-4 font-medium transition-all
                ${activeTab === tab.id
                  ? 'text-blue-400 border-b-2 border-blue-500 bg-slate-800/50'
                  : 'text-slate-400 hover:text-slate-300 hover:bg-slate-800/30'
                }
              `}
            >
              <span className="mr-2">{tab.icon}</span>
              {tab.name}
            </button>
          ))}
        </div>
      </div>

      {/* Tab Content */}
      <div className="p-6">
        {/* Summary Tab */}
        {activeTab === 'summary' && (
          <div className="space-y-6">
            {/* Task Info */}
            <div className="bg-slate-800/50 rounded-lg p-4 border border-slate-700">
              <h3 className="text-lg font-semibold text-slate-200 mb-3">Información de la Tarea</h3>
              <dl className="space-y-2">
                <div className="flex justify-between">
                  <dt className="text-slate-400">Descripción:</dt>
                  <dd className="text-slate-200 text-right max-w-md">{task.description}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-slate-400">Tipo:</dt>
                  <dd className="text-slate-200">{task.task_type}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-slate-400">Prioridad:</dt>
                  <dd className="text-slate-200 capitalize">{task.priority}</dd>
                </div>
              </dl>
            </div>

            {/* Subtasks */}
            {task.subtasks && task.subtasks.length > 0 && (
              <div>
                <h3 className="text-lg font-semibold text-slate-200 mb-3">
                  Subtareas ({task.subtasks.length})
                </h3>
                <div className="space-y-2">
                  {task.subtasks.map((subtask, index) => (
                    <div
                      key={index}
                      className="bg-slate-800/50 rounded-lg p-4 border border-slate-700 flex items-center justify-between"
                    >
                      <div className="flex items-center flex-1">
                        <div className={`w-3 h-3 rounded-full mr-3 ${statusColors[subtask.status]}`} />
                        <div className="flex-1">
                          <p className="text-slate-200 font-medium">{subtask.agent_type}</p>
                          <p className="text-sm text-slate-400 mt-1">{subtask.description}</p>
                        </div>
                      </div>
                      <span className="text-xs font-semibold text-slate-400 uppercase px-3 py-1 bg-slate-700 rounded-full">
                        {subtask.status.replace('_', ' ')}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {/* Deliverables Tab */}
        {activeTab === 'deliverables' && (
          <div className="space-y-6">
            <p className="text-slate-400 mb-6">
              Descarga los entregables generados por la colonia de agentes
            </p>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Report Download */}
              <button
                onClick={() => handleDownload('report')}
                disabled={status !== 'completed'}
                className={`
                  group relative overflow-hidden rounded-lg border-2 p-8
                  transition-all duration-200
                  ${status === 'completed'
                    ? 'border-blue-600 bg-gradient-to-br from-blue-900/50 to-blue-800/50 hover:from-blue-800/60 hover:to-blue-700/60 cursor-pointer'
                    : 'border-slate-700 bg-slate-800/30 cursor-not-allowed opacity-50'
                  }
                `}
              >
                <div className="text-center">
                  <div className={`text-6xl mb-4 ${status === 'completed' ? 'group-hover:scale-110' : ''} transition-transform`}>
                    📄
                  </div>
                  <h3 className="text-xl font-bold text-slate-100 mb-2">
                    Descargar Reporte
                  </h3>
                  <p className="text-sm text-slate-400 mb-4">
                    Reporte completo en Markdown con riesgos, historias de usuario y recomendaciones
                  </p>
                  <div className={`
                    inline-flex items-center px-4 py-2 rounded-lg font-semibold
                    ${status === 'completed'
                      ? 'bg-blue-600 text-white group-hover:bg-blue-500'
                      : 'bg-slate-700 text-slate-400'
                    }
                  `}>
                    <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                    </svg>
                    {status === 'completed' ? 'Descargar .md' : 'Esperando...'}
                  </div>
                </div>
              </button>

              {/* Code Download */}
              <button
                onClick={() => handleDownload('code')}
                disabled={status !== 'completed'}
                className={`
                  group relative overflow-hidden rounded-lg border-2 p-8
                  transition-all duration-200
                  ${status === 'completed'
                    ? 'border-emerald-600 bg-gradient-to-br from-emerald-900/50 to-emerald-800/50 hover:from-emerald-800/60 hover:to-emerald-700/60 cursor-pointer'
                    : 'border-slate-700 bg-slate-800/30 cursor-not-allowed opacity-50'
                  }
                `}
              >
                <div className="text-center">
                  <div className={`text-6xl mb-4 ${status === 'completed' ? 'group-hover:scale-110' : ''} transition-transform`}>
                    💾
                  </div>
                  <h3 className="text-xl font-bold text-slate-100 mb-2">
                    Descargar Código
                  </h3>
                  <p className="text-sm text-slate-400 mb-4">
                    Código fuente generado, patches y ejemplos de implementación
                  </p>
                  <div className={`
                    inline-flex items-center px-4 py-2 rounded-lg font-semibold
                    ${status === 'completed'
                      ? 'bg-emerald-600 text-white group-hover:bg-emerald-500'
                      : 'bg-slate-700 text-slate-400'
                    }
                  `}>
                    <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4" />
                    </svg>
                    {status === 'completed' ? 'Descargar código' : 'Esperando...'}
                  </div>
                </div>
              </button>
            </div>

            {status !== 'completed' && (
              <div className="bg-yellow-900/30 border border-yellow-700 rounded-lg p-4 mt-6">
                <div className="flex items-start">
                  <svg className="w-5 h-5 text-yellow-500 mt-0.5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                  </svg>
                  <div>
                    <h4 className="text-yellow-400 font-semibold">Tarea en proceso</h4>
                    <p className="text-yellow-300 text-sm mt-1">
                      Los entregables estarán disponibles cuando la tarea esté completada
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Debug Tab */}
        {activeTab === 'debug' && (
          <div>
            <div className="bg-slate-950 rounded-lg p-4 border border-slate-700 overflow-auto">
              <pre className="text-xs text-slate-300 font-mono">
                {JSON.stringify(taskData, null, 2)}
              </pre>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default TaskResult;
