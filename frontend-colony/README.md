# GEB Enterprise Colony - Frontend

Interfaz de usuario moderna para el sistema multiagente GEB-EnterpriseDevColony.

## 🚀 Tecnologías

- **React 18** - Biblioteca de UI
- **Vite** - Build tool y dev server
- **Tailwind CSS** - Framework de estilos
- **FastAPI Proxy** - Comunicación con el backend

## 📁 Estructura del Proyecto

```
frontend-colony/
├── src/
│   ├── components/
│   │   ├── DepartmentSelector.jsx   # Selector de departamentos
│   │   ├── TaskCreator.jsx          # Formulario de creación de tareas
│   │   └── TaskResult.jsx           # Visualizador de resultados con tabs
│   ├── App.jsx                      # Componente principal
│   ├── main.jsx                     # Entry point
│   └── index.css                    # Estilos globales con Tailwind
├── public/
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## 🛠️ Instalación

### Prerrequisitos

- Node.js 16+ y npm/yarn
- Backend de Enterprise Colony corriendo en puerto 8000

### Pasos

1. Instalar dependencias:
```bash
cd frontend-colony
npm install
```

2. Iniciar el servidor de desarrollo:
```bash
npm run dev
```

3. Abrir el navegador en: `http://localhost:3000`

## 🎯 Características

### 1. Selector de Departamentos

Cuatro opciones especializadas para enrutar tareas:

- **🏢 Gestión de Proyectos**: Product Owner, Project Manager, Scrum Master
- **🔄 Migración Legacy**: Architect, Backend Java, QA
- **🔒 Auditoría de Seguridad**: Security, Cyber Defense, Compliance
- **🤖 Automático**: Clasificación inteligente por IA

### 2. Creador de Tareas

Formulario para enviar tareas a la colonia:

- Descripción de la tarea
- Prioridad (Baja, Media, Alta, Crítica)
- Departamento seleccionado
- Envío a `/colony/task`

### 3. Visualizador de Resultados

Sistema de pestañas con tres vistas:

#### 📊 Resumen
- Barra de progreso en tiempo real
- Estado de la tarea
- Lista de subtareas con estados individuales
- Actualización automática cada 3 segundos

#### 📦 Entregables
- **Descargar Reporte**: Reporte completo en Markdown
- **Descargar Código**: Código generado y patches
- Indicador de tarea incompleta

#### 🔍 Debug
- Vista JSON completa de la respuesta
- Útil para desarrollo y debugging

## 🎨 Diseño

- **Dark Mode**: Tema oscuro profesional (Slate)
- **Responsive**: Adaptado para móviles, tablets y desktop
- **Animaciones**: Transiciones suaves y feedback visual
- **Iconos**: Emojis para mejor UX

## 🔄 Comunicación con Backend

El frontend se comunica con el backend mediante:

- **Proxy Vite**: Redirecciona `/colony/*` y `/health` al puerto 8000
- **Polling**: Actualización automática de estado cada 3s
- **Downloads**: Apertura de URLs en nueva pestaña para descargas

## 📝 Comandos Disponibles

```bash
# Desarrollo
npm run dev

# Build para producción
npm run build

# Preview del build
npm run preview
```

## 🌐 API Endpoints Consumidos

- `GET /health` - Estado del servidor
- `GET /colony/status` - Estado de la colonia
- `POST /colony/task` - Crear nueva tarea
- `GET /colony/report/{task_id}` - Obtener reporte de tarea
- `GET /colony/download/{task_id}/{file_type}` - Descargar entregables

## 🎯 Próximas Mejoras

- [ ] Historial de tareas completadas
- [ ] Búsqueda y filtrado de tareas
- [ ] Visualización de grafos de agentes
- [ ] Notificaciones en tiempo real (WebSockets)
- [ ] Exportación de reportes en PDF
- [ ] Dashboard de métricas

## 🤝 Contribuir

Este proyecto es parte del ecosistema GEB-EnterpriseDevColony.

## 📄 Licencia

MIT License
