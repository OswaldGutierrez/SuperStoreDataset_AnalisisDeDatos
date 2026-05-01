import chardet

# Detecta automáticamente la codificación del CSV
# evitando errores al leer caracteres especiales
with open("superstoreDataset.csv", "rb") as f:
    resultado = chardet.detect(f.read())

print(resultado)