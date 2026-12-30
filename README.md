# agro-tolima

ETL y análisis de la producción agrícola del Tolima con Python, pandas y SQLite.

## Qué hace
- **Extract:** lee el CSV de las Evaluaciones Agropecuarias Municipales (EVA).
- **Transform:** corrige el formato numérico, limpia las columnas y filtra el Tolima.
- **Load:** guarda el resultado en una base SQLite (`agro.db`).
- **Análisis:** consultas SQL y gráficas.

## Algunos resultados
- El arroz es el cultivo con más toneladas en el histórico del departamento.
- Entre 2007 y 2017, el arroz tuvo su máximo en 2007 y su mínimo en 2014.
- Planadas, Ataco y Líbano lideran la producción de café (2007 a 2017).
- 2006 y 2018 están incompletos para el arroz (un solo semestre).

## Cómo ejecutarlo (Windows)
1. Descarga el CSV desde [datos.gov.co](https://www.datos.gov.co/Agricultura-y-Desarrollo-Rural/Evaluaciones-Agropecuarias-Municipales-EVA/2pnw-mmge) y guárdalo como `datos.csv`.
2. Ejecuta:

```
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python analisis.py
```

## Tecnologías
Python, pandas, matplotlib, SQLite.