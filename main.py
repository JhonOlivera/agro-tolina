import pandas as pd
# Librería para graficar
import matplotlib.pyplot as plt
import sqlite3

# thousands="." : el punto separa miles (2.006 es 2006)
# decimal=","   : la coma separa decimales (17,33 es 17.33)
df = pd.read_csv("datos.csv", thousands=".", decimal=",")

# Quita los saltos de línea de los nombres de columnas
# (parte cada nombre en palabras y las une con un espacio)
df.columns = df.columns.str.split().str.join(" ")

# Primera fila, para revisar que los números se vean bien
print(df.iloc[0])

# Tipos de cada columna
df.info()

# Condición: True en las filas donde el departamento es Tolima
es_tolima = df["DEPARTAMENTO"] == "TOLIMA"

# Nueva tabla solo con esas filas (df no cambia)
tolima = df[es_tolima]

# Cuántas filas y columnas quedaron
print(tolima.shape)

# Cuenta las filas de cada cultivo y muestra los 10 más repetidos
print(tolima["CULTIVO"].value_counts().head(10))

# groupby: junta las filas que tienen el mismo cultivo
# ["Producción (t)"].sum(): suma las toneladas de cada grupo
produccion = tolima.groupby("CULTIVO")["Producción (t)"].sum()

#ordena de mayor a menor y muestra los 10 primeros
print(produccion.sort_values(ascending=False).head(10)) 

# Toma los 10 mayores y los ordena de menor a mayor
# (así el más grande queda arriba en la gráfica)
top10 = produccion.sort_values(ascending=False).head(10).sort_values()

# Barras horizontales, en millones de toneladas
(top10 / 1_000_000).plot(kind="barh")

plt.title("Tolima: cultivos con más producción (histórico)")
plt.xlabel("Millones de toneladas")
plt.ylabel("")
plt.tight_layout()   # evita que se corten los nombres
plt.show()           # abre la ventana con la gráfica

#declaramos la conexion de la base de datos donde se cargan los datos
conexion = sqlite3.connect("agro.db")
#guardamos los datos en una tabla limpia
tolima.to_sql("tolima", conexion, if_exists="replace", index=False)

#comprobamos con sql cuantas filas quedaron guardadas
print(pd.read_sql("SELECT COUNT(*) AS filas FROM tolima",conexion))