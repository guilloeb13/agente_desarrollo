import { useState } from 'react';

const DepartmentSelector = ({ onSelect, selectedDepartment }) => {
  const departments = [
    {
      id: 'management',
      name: 'Gestión de Proyectos',
      icon: '📊',
      description: 'Product Owner, Project Manager, Scrum Master',
      color: 'from-blue-600 to-blue-800'
    },
    {
      id: 'migration',
      name: 'Migración Legacy',
      icon: '🔄',
      description: 'Architect, Backend Java, QA',
      color: 'from-purple-600 to-purple-800'
    },
    {
      id: 'security_audit',
      name: 'Auditoría de Seguridad',
      icon: '🔒',
      description: 'Security, CyberDefense, Compliance',
      color: 'from-red-600 to-red-800'
    },
    {
      id: 'automatic',
      name: 'Automático',
      icon: '🤖',
      description: 'Detección automática de agentes',
      color: 'from-emerald-600 to-emerald-800'
    }
  ];

  return (
    <div className="mb-6">
      <label className="block text-sm font-medium text-slate-300 mb-3">
        Seleccionar Departamento
      </label>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {departments.map((dept) => (
          <button
            key={dept.id}
            onClick={() => onSelect(dept.id)}
            className={`
              relative p-6 rounded-lg border-2 transition-all duration-200
              ${selectedDepartment === dept.id
                ? 'border-blue-500 bg-gradient-to-br ' + dept.color
                : 'border-slate-700 bg-slate-800/50 hover:border-slate-600'
              }
              group cursor-pointer
            `}
          >
            {/* Selected indicator */}
            {selectedDepartment === dept.id && (
              <div className="absolute top-2 right-2 w-5 h-5 bg-blue-500 rounded-full flex items-center justify-center">
                <svg className="w-3 h-3 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              </div>
            )}

            {/* Icon */}
            <div className="text-4xl mb-3 group-hover:scale-110 transition-transform">
              {dept.icon}
            </div>

            {/* Title */}
            <h3 className={`
              text-lg font-semibold mb-2
              ${selectedDepartment === dept.id ? 'text-white' : 'text-slate-200'}
            `}>
              {dept.name}
            </h3>

            {/* Description */}
            <p className={`
              text-sm
              ${selectedDepartment === dept.id ? 'text-blue-100' : 'text-slate-400'}
            `}>
              {dept.description}
            </p>
          </button>
        ))}
      </div>
    </div>
  );
};

export default DepartmentSelector;
