import React, { useState, useEffect } from 'react';

const TaskResult = ({ taskId }) => {
  const [taskData, setTaskData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('summary');
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!taskId) return;

    const fetchTaskData = async () => {
      try {
        const response = await fetch(`/colony/report/${taskId}`);
        if (!response.ok) {
          throw new Error('Error al obtener el reporte de la tarea');
        }
        const data = await response.json();
        setTaskData(data);
        setLoading(false);
      } catch (err) {
        setError(err.message);
        setLoading(false);
      }
    };

    // Initial fetch
    fetchTaskData();

    // Poll every 3 seconds if task is not completed
    const interval = setInterval(() => {
      fetchTaskData();
    }, 3000);

    return () => clearInterval(interval);
  }, [taskId]);

  const handleDownload = (fileType) => {
    const url = `/colony/download/${taskId}/${fileType}`;
    window.open(url, '_blank');
  };

  const getStatusColor = (status) => {
    const colors = {
      pending: 'bg-yellow-600',
      in_progress: 'bg-blue-600',
      completed: 'bg-green-600',
      failed: 'bg-red-600',
      blocked: 'bg-orange-600'
    };
    return colors[status] || 'bg-gray-600';
  };

  const getStatusText = (status) => {
    const texts = {
      pending: 'Pendiente',
      in_progress: 'En Progreso',
      completed: 'Completado',
      failed: 'Fallido',
      blocked: 'Bloqueado'
    };
    return texts[status] || status;
  };

  if (loading) {
    return (
      <div className="bg-slate-900 rounded-lg shadow-xl p-6 border border-slate-800">
        <div className="flex items-center justify-center py-12">
          <svg className="animate-spin h-10 w-10 text-blue-500" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          <span className="ml-3 text-slate-300">Cargando información de la tarea...</span>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-slate-900 rounded-lg shadow-xl p-6 border border-red-800">
        <div className="text-red-400">
          <p className="font-semibold">Error:</p>
          <p>{error}</p>
        </div>
      </div>
    );
  }

  if (!taskData) {
    return null;
  }

  const progress = taskData.progress || 0;
  const subtasks = taskData.subtasks || [];

  return (
    <div className="bg-slate-900 rounded-lg shadow-xl border border-slate-800 overflow-hidden">
      {/* Header */}
      <div className="bg-gradient-to-r from-slate-800 to-slate-900 p-6 border-b border-slate-700">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold text-slate-100 mb-2">
              Resultados de la Tarea
            </h2>
            <p className="text-slate-400 text-sm">ID: {taskId}</p>
          </div>
          <div className={`px-4 py-2 rounded-full ${getStatusColor(taskData.status)}`}>
            <span className="text-white font-semibold">{getStatusText(taskData.status)}</span>
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex border-b border-slate-700 bg-slate-800">
        <button
          onClick={() => setActiveTab('summary')}
          className={`px-6 py-3 font-semibold transition-colors ${
            activeTab === 'summary'
              ? 'text-blue-400 border-b-2 border-blue-400 bg-slate-900'
              : 'text-slate-400 hover:text-slate-300'
          }`}
        >
          📊 Resumen
        </button>
        <button
          onClick={() => setActiveTab('deliverables')}
          className={`px-6 py-3 font-semibold transition-colors ${
            activeTab === 'deliverables'
              ? 'text-blue-400 border-b-2 border-blue-400 bg-slate-900'
              : 'text-slate-400 hover:text-slate-300'
          }`}
        >
          📦 Entregables
        </button>
        <button
          onClick={() => setActiveTab('debug')}
          className={`px-6 py-3 font-semibold transition-colors ${
            activeTab === 'debug'
              ? 'text-blue-400 border-b-2 border-blue-400 bg-slate-900'
              : 'text-slate-400 hover:text-slate-300'
          }`}
        >
          🔍 Debug
        </button>
      </div>

      {/* Tab Content */}
      <div className="p-6">
        {/* Summary Tab */}
        {activeTab === 'summary' && (
          <div>
            {/* Progress Bar */}
            <div className="mb-6">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm font-medium text-slate-300">Progreso</span>
                <span className="text-sm font-semibold text-blue-400">{progress.toFixed(0)}%</span>
              </div>
              <div className="w-full bg-slate-700 rounded-full h-3 overflow-hidden">
                <div
                  className="bg-gradient-to-r from-blue-500 to-purple-500 h-3 rounded-full transition-all duration-500"
                  style={{ width: `${progress}%` }}
                />
              </div>
            </div>

            {/* Task Description */}
            <div className="mb-6">
              <h3 className="text-lg font-semibold text-slate-200 mb-2">Descripción</h3>
              <p className="text-slate-400 bg-slate-800 p-4 rounded-lg">{taskData.description}</p>
            </div>

            {/* Subtasks */}
            <div>
              <h3 className="text-lg font-semibold text-slate-200 mb-3">Subtareas ({subtasks.length})</h3>
              <div className="space-y-2">
                {subtasks.map((subtask) => (
                  <div
                    key={subtask.id}
                    className="flex items-center justify-between p-4 bg-slate-800 rounded-lg border border-slate-700"
                  >
                    <div className="flex-1">
                      <p className="font-medium text-slate-200">{subtask.agent_type}</p>
                      <p className="text-sm text-slate-400 mt-1">{subtask.description}</p>
                    </div>
                    <div className={`px-3 py-1 rounded-full text-xs font-semibold ${getStatusColor(subtask.status)}`}>
                      {getStatusText(subtask.status)}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Deliverables Tab */}
        {activeTab === 'deliverables' && (
          <div className="space-y-4">
            <p className="text-slate-300 mb-6">
              Descarga los entregables generados por la colonia de agentes:
            </p>

            <button
              onClick={() => handleDownload('report')}
              className="w-full flex items-center justify-between p-6 bg-gradient-to-r from-blue-600 to-blue-700 rounded-lg hover:from-blue-700 hover:to-blue-800 transition-all duration-200 shadow-lg hover:shadow-xl group"
            >
              <div className="flex items-center space-x-4">
                <div className="text-4xl">📄</div>
                <div className="text-left">
                  <h4 className="text-xl font-bold text-white">Descargar Reporte</h4>
                  <p className="text-blue-100 text-sm">Reporte completo en formato Markdown</p>
                </div>
              </div>
              <svg className="w-6 h-6 text-white group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
              </svg>
            </button>

            <button
              onClick={() => handleDownload('code')}
              className="w-full flex items-center justify-between p-6 bg-gradient-to-r from-purple-600 to-purple-700 rounded-lg hover:from-purple-700 hover:to-purple-800 transition-all duration-200 shadow-lg hover:shadow-xl group"
            >
              <div className="flex items-center space-x-4">
                <div className="text-4xl">💾</div>
                <div className="text-left">
                  <h4 className="text-xl font-bold text-white">Descargar Código</h4>
                  <p className="text-purple-100 text-sm">Código generado y patches propuestos</p>
                </div>
              </div>
              <svg className="w-6 h-6 text-white group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
              </svg>
            </button>

            {taskData.status !== 'completed' && (
              <div className="mt-4 p-4 bg-yellow-900/30 border border-yellow-700 rounded-lg">
                <p className="text-yellow-300 text-sm">
                  ⚠️ La tarea aún no ha finalizado. Los entregables pueden estar incompletos.
                </p>
              </div>
            )}
          </div>
        )}

        {/* Debug Tab */}
        {activeTab === 'debug' && (
          <div>
            <h3 className="text-lg font-semibold text-slate-200 mb-3">Datos JSON Completos</h3>
            <pre className="bg-slate-950 p-4 rounded-lg overflow-x-auto text-sm text-green-400 border border-slate-700">
              {JSON.stringify(taskData, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </div>
  );
};

export default TaskResult;
