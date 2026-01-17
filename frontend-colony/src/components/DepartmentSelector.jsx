import React, { useState } from 'react';

const DepartmentSelector = ({ onDepartmentChange }) => {
  const [selectedDept, setSelectedDept] = useState('automatic');

  const departments = [
    {
      id: 'management',
      title: 'Gestión de Proyectos',
      icon: '📋',
      description: 'Product Owner, Project Manager, Scrum Master',
      color: 'from-blue-600 to-blue-800'
    },
    {
      id: 'migration',
      title: 'Migración Legacy',
      icon: '🔄',
      description: 'Architect, Backend Java, QA',
      color: 'from-purple-600 to-purple-800'
    },
    {
      id: 'security_audit',
      title: 'Auditoría de Seguridad',
      icon: '🔒',
      description: 'Security, Cyber Defense, Compliance',
      color: 'from-red-600 to-red-800'
    },
    {
      id: 'automatic',
      title: 'Automático',
      icon: '🤖',
      description: 'Clasificación inteligente por IA',
      color: 'from-green-600 to-green-800'
    }
  ];

  const handleSelect = (deptId) => {
    setSelectedDept(deptId);
    // Send null for automatic, otherwise send the department id
    onDepartmentChange(deptId === 'automatic' ? null : deptId);
  };

  return (
    <div className="mb-6">
      <h3 className="text-lg font-semibold text-slate-200 mb-3">
        Selecciona el Departamento
      </h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {departments.map((dept) => (
          <button
            key={dept.id}
            onClick={() => handleSelect(dept.id)}
            className={`
              relative overflow-hidden rounded-lg p-4 text-left transition-all duration-200
              ${selectedDept === dept.id
                ? `bg-gradient-to-br ${dept.color} ring-2 ring-white shadow-lg scale-105`
                : 'bg-slate-800 hover:bg-slate-700 border border-slate-700'
              }
            `}
          >
            <div className="flex items-start space-x-3">
              <div className="text-3xl">{dept.icon}</div>
              <div className="flex-1">
                <h4 className="font-bold text-white mb-1">{dept.title}</h4>
                <p className={`text-sm ${selectedDept === dept.id ? 'text-slate-100' : 'text-slate-400'}`}>
                  {dept.description}
                </p>
              </div>
            </div>
            {selectedDept === dept.id && (
              <div className="absolute top-2 right-2">
                <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
              </div>
            )}
          </button>
        ))}
      </div>
    </div>
  );
};

export default DepartmentSelector;
