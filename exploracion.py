# =============================================================================
# ANÁLISIS EXPLORATORIO DE DATOS — CADENA DE SUPERMERCADOS
# =============================================================================
# Contexto del problema:
# Una cadena de supermercados busca entender qué productos, regiones, categorías
# y segmentos de clientes son más rentables para optimizar su estrategia comercial.
# El objetivo final es identificar patrones que permitan tomar decisiones de negocio
# y, en fases posteriores, construir un modelo de regresión para predecir Ventas o Beneficio.
# =============================================================================

import pandas as pd

# -----------------------------------------------------------------------------
# PASO 1: CARGA DEL CONJUNTO DE DATOS
# -----------------------------------------------------------------------------

df = pd.read_csv("superstoreDataset.csv", encoding="latin-1")


# =============================================================================
# PASO 2: INSPECCIÓN INICIAL
# =============================================================================
# Antes de cualquier análisis, es fundamental conocer la estructura general del
# conjunto de datos: cuántos registros tiene, qué columnas lo componen, entre otras.

print("Dimensiones del dataframe:", df.shape)
print("\nPrimeras filas del dataframe:\n", df.head())
print("\nÚltimas filas del dataframe:\n", df.tail())
print("\nFilas aleatorias del dataframe:\n", df.sample())
print("\nInformación del dataframe:")
df.info()


# =============================================================================
# PASO 3: CALIDAD DEL DATO
# =============================================================================
# Evaluamos la integridad del dataset identificando valores nulos, duplicados
# y la distribución estadística de las variables numéricas.

print("\nCantidad de valores nulos por columna\n", df.isna().sum())
print("\nPorcentaje de valores nulos por columna\n", df.isna().mean().round(4))
print("\nNúmero de filas duplicadas\n", df.duplicated().sum())


# =============================================================================
# PASO 4: ESTADÍSTICA DESCRIPTIVA
# =============================================================================
# Resumimos las principales características numéricas y categóricas del dataset.
print("\nResumen estadístico de las variables numéricas\n", df.describe())
print("\nResumen estadístico de todas las columnas\n", df.describe(include="all"))


# =============================================================================
# PASO 5: CORRELACIÓN ENTRE VARIABLES NUMÉRICAS
# =============================================================================

# Matriz de correlación entre variables numéricas
corr_matrix = df.corr(numeric_only=True).round(3)

print(corr_matrix)

# Ejemplo de interpretación específica
print("\nCorrelación Discount vs Profit:")
print(corr_matrix.loc['Discount', 'Profit'])


# =============================================================================
# PASO 6: ANÁLISIS TEMPORAL (RESAMPLE)
# =============================================================================

# Convertir la columna a tipo datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Establecer como índice (requisito para resample)
df = df.set_index("Order Date")

# Agrupar por mes y calcular suma de variables clave
df_mensual = df.resample("ME")[["Sales", "Profit", "Quantity"]].sum()

print(df_mensual)

# Ejemplo de análisis específico
print("\nVentas mensuales:")
print(df_mensual["Sales"])