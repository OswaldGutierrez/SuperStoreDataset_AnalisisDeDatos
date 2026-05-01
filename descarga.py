import kagglehub, shutil, os

# Descarga el dataset desde Kaggle
path = kagglehub.dataset_download("vivek468/superstore-dataset-final")
archivo = os.listdir(path)[0]

# Copia el CSV descargado al directorio del proyecto
shutil.copy2(
    os.path.join(path, archivo),
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "superstoreDataset.csv")
)