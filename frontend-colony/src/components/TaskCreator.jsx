import React, { useState } from 'react';
import DepartmentSelector from './DepartmentSelector';

const TaskCreator = ({ onTaskCreated }) => {
  const [description, setDescription] = useState('');
  const [priority, setPriority] = useState('medium');
  const [department, setDepartment] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!description.trim()) {
      alert('Por favor ingresa una descripción de la tarea');
      return;
    }

    setIsSubmitting(true);

    try {
      const payload = {
        description: description.trim(),
        priority,
        metadata: department ? { department } : {}
      };

      const response = await fetch('/colony/task', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error('Error al crear la tarea');
      }

      const data = await response.json();

      // Notify parent component
      if (onTaskCreated) {
        onTaskCreated(data);
      }

      // Reset form
      setDescription('');
      setPriority('medium');
      setDepartment(null);

    } catch (error) {
      console.error('Error:', error);
      alert('Error al crear la tarea: ' + error.message);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="bg-slate-900 rounded-lg shadow-xl p-6 mb-6 border border-slate-800">
      <h2 className="text-2xl font-bold text-slate-100 mb-6 flex items-center">
        <span className="text-3xl mr-3">🚀</span>
        Crear Nueva Tarea
      </h2>

      <form onSubmit={handleSubmit}>
        {/* Department Selector */}
        <DepartmentSelector onDepartmentChange={setDepartment} />

        {/* Task Description */}
        <div className="mb-4">
          <label htmlFor="description" className="block text-sm font-medium text-slate-300 mb-2">
            Descripción de la Tarea
          </label>
          <textarea
            id="description"
            rows="4"
            className="w-full px-4 py-3 bg-slate-800 border border-slate-700 rounded-lg text-slate-100 placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="Ej: Audita el repositorio Java y genera reporte de vulnerabilidades..."
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            disabled={isSubmitting}
          />
        </div>

        {/* Priority Selector */}
        <div className="mb-6">
          <label htmlFor="priority" className="block text-sm font-medium text-slate-300 mb-2">
            Prioridad
          </label>
          <select
            id="priority"
            className="w-full px-4 py-3 bg-slate-800 border border-slate-700 rounded-lg text-slate-100 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            value={priority}
            onChange={(e) => setPriority(e.target.value)}
            disabled={isSubmitting}
          >
            <option value="low">Baja</option>
            <option value="medium">Media</option>
            <option value="high">Alta</option>
            <option value="critical">Crítica</option>
          </select>
        </div>

        {/* Submit Button */}
        <button
          type="submit"
          disabled={isSubmitting}
          className={`
            w-full py-3 px-6 rounded-lg font-semibold text-white transition-all duration-200
            ${isSubmitting
              ? 'bg-slate-700 cursor-not-allowed'
              : 'bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 shadow-lg hover:shadow-xl'
            }
          `}
        >
          {isSubmitting ? (
            <span className="flex items-center justify-center">
              <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Creando tarea...
            </span>
          ) : (
            'Crear Tarea'
          )}
        </button>
      </form>
    </div>
  );
};

export default TaskCreator;
