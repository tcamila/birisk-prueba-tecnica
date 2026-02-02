Prueba Técnica BiRisk – Pipeline de Datos

Este repositorio implementa un pipeline ETL completo en PySpark siguiendo la arquitectura Medallion (Bronze → Silver → Gold) para procesar eventos de crédito, validar calidad de datos y generar métricas de negocio con reportes gráficos automáticos.

El pipeline cubre:

Ingesta de datos crudos

Limpieza y enriquecimiento

Cuarentena de registros inválidos

Agregaciones analíticas

Generación de reportes

Validaciones automáticas al final del proceso

Arquitectura
Bronze  →  Silver (Clean / Quarantine)  →  Gold  →  Reports


Bronze: datos crudos con auditoría

Silver Clean: datos transformados y enriquecidos

Silver Quarantine: registros inválidos

Gold: KPIs agregados

Reports: visualizaciones en PNG

Validation: controles automáticos de calidad

Estructura del Proyecto
birisk-prueba-tecnica/
├── data/
│   ├── input/               # Datos de entrada
│   ├── bronze/              # Datos crudos
│   ├── silver/              # Datos limpios
│   ├── silver_quarantine/   # Registros inválidos
│   ├── gold/                # KPIs agregados
│   └── reports/             # Gráficos finales
├── src/
│   ├── config/              # Configuración del proyecto
│   ├── utils/               # Funciones auxiliares
│   ├── pipelines/           # Lógica ETL por capa
│   ├── reports/             # Generación de gráficos
│   └── validation/          # Validaciones automáticas
├── run_all.sh               # Orquestador del pipeline
├── requirements.txt
└── README.md

 Requisitos

Python 3.10+

Java 17 (requerido por Spark)

PySpark

virtualenv

Instalación

Crear y activar entorno virtual:

python3 -m venv .venv
source .venv/bin/activate


Instalar dependencias:

pip install -r requirements.txt

Ejecución

Para correr todo el pipeline de forma secuencial:

bash run_all.sh


Este script ejecuta:

Ingesta → Bronze

Transformaciones → Silver

Validaciones y cuarentena

KPIs → Gold

Reportes gráficos

Validaciones finales

Resultados por Capa
Bronze

Datos crudos en formato Parquet

Auditoría:

archivo fuente

timestamp de carga

Silver
Clean

Limpieza de campos

Normalización de strings

Enriquecimiento con tablas de referencia

Conversión de tipos

Quarantine

Registros que violan reglas de calidad:

valores negativos

campos obligatorios vacíos

claves inválidas

Gold

KPIs agregados por:

región

producto

mes

Ejemplos:

total de créditos

promedio por producto

número de eventos

Reports

Gráficos en formato PNG

Generados desde la capa Gold

Guardados en:

data/reports/

Validación Automática

Al finalizar el pipeline se ejecuta:

src/validation/validate_outputs.py


Este script verifica:

 existencia de carpetas esperadas

 tablas con filas (> 0)

 ausencia de columnas duplicadas

 generación de reportes PNG

Si alguna validación falla:

el pipeline termina con exit code = 1

Esto permite integración futura con CI/CD.

Calidad de Datos

Las reglas actuales incluyen:

columnas obligatorias no nulas

valores numéricos positivos

claves válidas

eliminación de duplicados

normalización textual

Los registros inválidos se envían automáticamente a:

data/silver_quarantine/
