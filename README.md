# Script Renombrador de Directorios - Nerdearla 2025

## Descripción

Este script fue desarrollado para el evento **Nerdearla**, automatizando la tarea de renombrar directorios que contengan espacios en sus nombres, reemplazándolos por guiones bajos (`_`).

## ¿Qué hace el script?

- Recorre recursivamente todos los directorios desde la ruta especificada
- Identifica directorios cuyos nombres contengan espacios
- Los renombra automáticamente reemplazando espacios por guiones bajos
- Muestra un reporte de los cambios realizados

## Uso

### Uso básico (directorio actual):
```bash
python rename_directories.py
```

### Especificar una ruta:
```bash
python rename_directories.py "C:\mi\ruta\objetivo"
```

## Ejemplos

**Antes:**
```
mi proyecto/
├── carpeta con espacios/
├── otra carpeta/
└── sin espacios/
```

**Después:**
```
mi_proyecto/
├── carpeta_con_espacios/
├── otra_carpeta/
└── sin espacios/
```

## Requisitos

- Python 3.x
- Permisos de escritura en los directorios objetivo

## Precauciones

- El script modifica nombres de directorios permanentemente
- Se recomienda hacer una copia de seguridad antes de ejecutar
- Verifica que no haya aplicaciones usando los directorios antes de renombrar

---
*Script desarrollado para Nerdearla - Automatizando tareas repetitivas con Python* 🐍