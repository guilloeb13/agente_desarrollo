# Frontend Colony - React + Vite + Tailwind

Interfaz de usuario para GEB-EnterpriseDevColony.

## 🚀 Inicio Rápido

```bash
# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
npm run dev

# Compilar para producción
npm run build
```

## 📋 Características

- ✅ Selección de departamentos para especialización de tareas
- ✅ Visualización en tiempo real del progreso de tareas
- ✅ Sistema de pestañas (Resumen, Entregables, Debug)
- ✅ Descarga de reportes en Markdown
- ✅ Descarga de código generado
- ✅ Historial de tareas
- ✅ Diseño dark mode con Tailwind CSS

## 🎨 Componentes

### DepartmentSelector
Selector visual de departamentos con 4 opciones:
- 📊 Gestión de Proyectos
- 🔄 Migración Legacy
- 🔒 Auditoría de Seguridad
- 🤖 Automático

### TaskCreator
Formulario para crear nuevas tareas con:
- Selector de departamento
- Área de texto para descripción
- Selector de prioridad
- Validación y manejo de errores

### TaskResult
Visualización de resultados con:
- Tabs: Resumen, Entregables, Debug
- Barra de progreso
- Lista de subtareas por agente
- Botones de descarga

## 🔌 API Integration

El frontend se conecta a la API del backend en `http://localhost:8000`:

- `POST /colony/task` - Crear tarea
- `GET /colony/report/{task_id}` - Obtener estado de tarea
- `GET /colony/download/{task_id}/{file_type}` - Descargar entregables

## 🎨 Tailwind Config

Configurado con tema oscuro (slate):
- Background: `slate-950`
- Borders: `slate-700`
- Text: `slate-100` to `slate-400`
- Accents: Blue, Purple, Emerald, Red

## 📱 Responsive

Diseño totalmente responsive con breakpoints:
- Mobile-first
- Grid adaptativo para departamentos
- Layouts flexibles
