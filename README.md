# SOAT Market Intelligence

## Descripción del proyecto

Proyecto de análisis de datos e inteligencia de mercado orientado a identificar oportunidades comerciales para servicios jurídicos relacionados con reclamaciones SOAT en Colombia.

El estudio comienza en municipios de la Sabana de Bogotá y su entorno, utilizando información pública sobre vehículos involucrados en accidentes de tránsito y proyecciones de población.

Los resultados servirán como punto de partida para una investigación de competencia, demanda de servicios legales y estrategias de marketing digital para L&L Grupo Legal.

## Objetivo

Analizar información territorial y de mercado para apoyar la identificación de segmentos potenciales de clientes y el diseño de una estrategia de captación digital basada en datos.

## Herramientas utilizadas

- Python
- Pandas
- Visual Studio Code
- Git y GitHub
- Archivos CSV y Excel
- Markdown

## Fuentes de datos

- Registros de vehículos involucrados en accidentes de tránsito.
- Proyecciones de población municipal del DANE.

Los archivos originales se conservan localmente y no se incluyen por ahora en el repositorio.

## Metodología

1. Exploración y revisión de calidad de los datos.
2. Conversión y filtrado de fechas.
3. Selección de registros por departamento, municipio y año.
4. Consulta de proyecciones de población.
5. Cálculo de tasas de registros por cada 100.000 habitantes.
6. Comparación territorial y documentación de resultados.

## Resultados preliminares — 2025

| Municipio | Registros | Tasa por 100.000 habitantes |
|---|---:|---:|
| Cajicá | 175 | 142,50 |
| Mosquera | 183 | 101,70 |
| Chía | 176 | 101,31 |
| Funza | 75 | 61,34 |

Los registros corresponden a vehículos involucrados en accidentes clasificados como "CON HERIDOS".

**Limitación importante:** estos registros no representan accidentes únicos, personas lesionadas ni reclamaciones SOAT viables. Por tanto, las tasas no permiten determinar por sí solas el potencial comercial de un municipio.

## Estado del proyecto

**En desarrollo.**

Próximas actividades:

- Ampliar la comparación territorial a 12 municipios.
- Investigar información relevante sobre lesiones y reclamaciones.
- Analizar la competencia en servicios jurídicos.
- Investigar la demanda digital.
- Diseñar una estrategia inicial de marketing y captación de clientes.

## Organización del repositorio

- `exploracion.py`: procesamiento y análisis de datos.
- `reports/`: tablas, resultados y documentación.
- `.gitignore`: exclusión de archivos locales y temporales.

## Alcance

Los resultados son preliminares y están sujetos a la cobertura, calidad y limitaciones de las fuentes consultadas. El proyecto busca apoyar decisiones comerciales mediante evidencia, sin asumir que una mayor cantidad de registros equivale directamente a una mayor demanda de servicios jurídicos.