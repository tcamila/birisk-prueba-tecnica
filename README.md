Prueba Técnica BiRisk – Pipeline de Datos

Este proyecto implementa un pipeline ETL completo para procesar eventos de crédito usando PySpark y la arquitectura Medallion (Bronze, Silver y Gold).

birisk-prueba-tecnica/
├── data/
│   ├── input/
│   ├── bronze/
│   ├── silver/
│   ├── silver_quarantine/
│   ├── gold/
│   └── reports/
├── src/
│   ├── config/
│   ├── utils/
│   ├── pipelines/
│   ├── reports/
│   └── validation/
├── run_all.sh
├── requirements.txt
└── README.md

Requisitos

Python 3.10 o superior

Java 17 (necesario para PySpark)

PySpark

Virtualenv

Instalación

Crea y activa un entorno virtual, luego instala las dependencias:

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Ejecución

Para ejecutar el pipeline completo (ingesta, transformación, analítica, reportes y validación) de forma secuencial:

bash run_all.sh

Salidas por capa

Bronze: Ingesta de datos crudos en formato Parquet con auditoría básica (archivo fuente, timestamp de carga).

Silver:

Clean: Datos enriquecidos unidos con tablas de referencia, strings estandarizados.

Quarantine: Filas que fallan reglas de calidad (ej. valores negativos, claves inválidas).

Gold: KPIs de negocio agregados (por región, producto y mes).

Reports: Gráficos PNG generados a partir de datos Gold en data/reports/.

Validación automática

El script src/validation/validate_outputs.py realiza las siguientes verificaciones al finalizar el pipeline:

Verifica que existan todos los directorios de salida esperados.

Asegura que todas las tablas contengan filas (count > 0).

Revisa que no haya columnas duplicadas en los datasets.

Confirma que se generaron las imágenes de reporte (PNG).

Sale con código de error 1 si alguna verificación falla.

Resultados por Capa

Bronze
Datos crudos guardados en formato Parquet, con información básica como archivo origen y fecha de carga.

Silver

Clean: Datos limpios y enriquecidos con tablas de referencia, y textos estandarizados.

Quarantine: Filas que no cumplen reglas de calidad (por ejemplo valores negativos o campos obligatorios vacíos).

Gold
Indicadores del negocio (KPIs) agregados por región, producto y mes.

Reports
Gráficos en formato PNG generados desde la capa Gold y guardados en data/reports/.

Validación Automática

El script src/validation/validate_outputs.py revisa al final del pipeline que todo esté bien:

Verifica que existan las carpetas de salida.

Revisa que las tablas tengan datos (más de 0 filas).

Valida que no haya columnas duplicadas.

Confirma que se hayan generado las imágenes de los reportes (PNG).

Termina con error (código 1) si alguna validación falla.