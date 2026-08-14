"""
================================================================
Asignatura : PCIA5049 · Redes Neuronales
Actividad  : Ejercicio S1
Autor(es)  : Juan_Garcia-Duban_vargas
Fecha      : 2026-08-14
Versión    : 1.0
----------------------------------------------------------------
CONTROL DE CAMBIOS
Ver.  Fecha        Autor        Descripción
1.0   2026-08-14   [Inicial]    Ejercicio S1
================================================================
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carga el dataset
df = pd.read_csv("valorant-stats.csv")
print(df.to_string())

# ESTADÍSTICAS DE INTERÉS
print("\nESTADÍSTICAS")
print(df.describe())
print("\nInterpretacion:")
print("Se observa que el precio promedio de las armas es de ~1629 créditos, y el daño a la cabeza (HDMG_0) tiene una variación gigante, yendo desde 34 hasta 255 puntos.")

# VISUALIZACIONES
sns.set_theme(style="whitegrid")

# Histograma
plt.figure(figsize=(6,4))
# Reemplazamos "Variable_Interes" por la columna real "Price"
sns.histplot(df["Price"], kde=True, color='crimson')
plt.title("Histograma: Distribución de Precios", fontweight='bold')
plt.xlabel("Precio (Créditos)")
plt.ylabel("Frecuencia")
plt.tight_layout()
print("\n Histograma: La economía del juego concentra la mayoría de las armas por debajo de los 3000 créditos.")
plt.show()

# Boxplot
plt.figure(figsize=(8,5))
# Usamos el Daño a la Cabeza distribuido por el Tipo de Arma
sns.boxplot(x="Weapon Type", y="HDMG_0", data=df, hue="Weapon Type", legend=False, palette="Set2")
plt.title("Boxplot: Daño a la Cabeza según Tipo de Arma", fontweight='bold')
plt.xlabel("Tipo de Arma")
plt.ylabel("Daño a la Cabeza (Rango 0)")
plt.tight_layout()
print("Boxplot: Los Snipers y Rifles tienen el daño crítico más alto, mientras que las pistolas (Sidearm) tienen la mayor dispersión de daño.")
plt.show()

# Scatterplot
plt.figure(figsize=(8,5))
# Relacionamos Cadencia vs Daño
sns.scatterplot(x="Fire Rate", y="HDMG_0", size="Price", sizes=(50, 300), hue="Weapon Type", data=df)
plt.title("Dispersión: Cadencia de Fuego vs Daño a la Cabeza", fontweight='bold')
plt.xlabel("Cadencia de Fuego")
plt.ylabel("Daño a la Cabeza")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
print("Scatterplot: Existe una correlación inversa clara; las armas más letales de un tiro disparan mucho más lento.")
plt.show()