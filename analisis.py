import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


conexion = sqlite3.connect("agro.db")

#suma las toneladas de arroz cada anio
consulta = """
SELECT "AÑO", SUM("Producción (t)") AS toneladas
FROM tolima
WHERE CULTIVO = 'ARROZ' AND "AÑO" BETWEEN 2007 AND 2017
GROUP BY "AÑO"
ORDER BY "AÑO"
"""

arroz = pd.read_sql(consulta,conexion)
conexion.close()

print(arroz)


#grafica
arroz.plot(x="AÑO", y="toneladas", kind="line", marker="o")
plt.title("Arroz en el Tolima por Año")
plt.tight_layout()
plt.show()

# idxmax / idxmin: posición del valor más alto y del más bajo
# loc: trae la fila que está en esa posición
print("Máximo:")
print(arroz.loc[arroz["toneladas"].idxmax()])
print("Mínimo:")
print(arroz.loc[arroz["toneladas"].idxmin()])

conexion = sqlite3.connect("agro.db")

# Toneladas de arroz por cada periodo (A = primer semestre, B = segundo)
periodos = pd.read_sql("""
SELECT "AÑO", PERIODO, SUM("Producción (t)") AS toneladas
FROM tolima
WHERE CULTIVO = 'ARROZ' AND "AÑO" IN (2006, 2007, 2017, 2018)
GROUP BY "AÑO", PERIODO
ORDER BY PERIODO
""", conexion)
conexion.close()

print(periodos)

conexion = sqlite3.connect("agro.db")

municipios = pd.read_sql("""
SELECT MUNICIPIO, SUM("Producción (t)") AS toneladas
FROM tolima
WHERE CULTIVO = 'ARROZ' AND "AÑO" BETWEEN 2007 AND 2017
GROUP BY MUNICIPIO
ORDER BY toneladas DESC
LIMIT 5
""", conexion)
conexion.close()

print(municipios)

conexion = sqlite3.connect("agro.db")
municipios = pd.read_sql("""
SELECT MUNICIPIO, SUM("Producción (t)") AS toneladas
FROM tolima
WHERE CULTIVO = 'CAFE' AND "AÑO" BETWEEN 2007 AND 2017
GROUP BY MUNICIPIO
ORDER BY toneladas DESC
LIMIT 3                         
                         
    
""",conexion)
conexion.close()
print(municipios)

# Una función: el código se escribe una vez y se usa muchas
def top_municipios(cultivo, cuantos=5):
    conexion = sqlite3.connect("agro.db")
    # Los ? se reemplazan por los valores de params, en orden
    resultado = pd.read_sql("""
    SELECT MUNICIPIO, SUM("Producción (t)") AS toneladas
    FROM tolima
    WHERE CULTIVO = ? AND "AÑO" BETWEEN 2007 AND 2017
    GROUP BY MUNICIPIO
    ORDER BY toneladas DESC
    LIMIT ?
    """, conexion, params=(cultivo, cuantos))
    conexion.close()
    return resultado

print(top_municipios("CAFE", 3))
print(top_municipios("PLATANO"))
print(top_municipios("MAIZ"))