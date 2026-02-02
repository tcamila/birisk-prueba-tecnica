#!/bin/bash
# Salir inmediatamente si un comando falla
set -e

# --- Configuración ---
# Carpeta raíz del proyecto
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="${PROJECT_ROOT}"

# Activar entorno virtual
if [ -d "${PROJECT_ROOT}/.venv" ]; then
    source "${PROJECT_ROOT}/.venv/bin/activate"
    echo "Entorno virtual .venv activado"
else
    echo "ADVERTENCIA: No se encontró .venv. Ejecutando con el entorno actual."
fi

# Configurar JAVA_HOME para PySpark (Java 17)
# Intentar encontrar Java 17 automáticamente en macOS
if [ -x "/usr/libexec/java_home" ]; then
    export JAVA_HOME=$(/usr/libexec/java_home -v 17)
    echo "JAVA_HOME configurado en $JAVA_HOME"
fi

echo "=========================================="
echo "Iniciando ejecución del pipeline"
echo "Raíz del proyecto: ${PROJECT_ROOT}"
echo "=========================================="

# --- Paso 1: Ingesta Bronze ---
echo ""
echo "[PASO 1/5] Ejecutando Ingesta Bronze..."
python src/pipelines/01_bronze_ingest.py
echo ">> Ingesta Bronze completada"

# --- Paso 2: Transformación Silver ---
echo ""
echo "[PASO 2/5] Ejecutando Transformación Silver..."
python src/pipelines/02_silver_transform.py
echo ">> Transformación Silver completada"

# --- Paso 3: Analítica Gold ---
echo ""
echo "[PASO 3/5] Ejecutando Analítica Gold..."
python src/pipelines/03_gold_analytics.py
echo ">> Analítica Gold completada"

# --- Paso 4: Generación de Reportes ---
echo ""
echo "[PASO 4/5] Generando reportes..."
python src/reports/generate_charts.py
echo ">> Generación de reportes completada"

# --- Paso 5: Validación Final ---
echo ""
echo "[PASO 5/5] Ejecutando validaciones..."
python src/validation/validate_outputs.py
echo ">> Validaciones completadas"

# --- Paso 6: Limpieza ---
echo ""
echo "[PASO 6/6] Limpieza..."
python src/utils/cleanup_empty.py
echo ">> Limpieza completada"

echo ""
echo "=========================================="
echo "ÉXITO: Todos los pasos del pipeline finalizaron correctamente."
echo "=========================================="
