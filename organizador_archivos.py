import os
import shutil

carpeta = "carpeta_prueba"

categorias = {
    "PDFs": [".pdf"],
    "Imagenes": [".jpg", ".png"],
    "Excel": [".xlsx", ".csv"],
    "Documentos": [".txt", ".pptx"]
}

archivos = os.listdir(carpeta)

for archivo in archivos:
    ruta_completa = os.path.join(carpeta, archivo)
    
    if os.path.isfile(ruta_completa):
        nombre, extension = os.path.splitext(archivo)
        
        for categoria, extensiones in categorias.items():
            if extension.lower() in extensiones:
                carpeta_destino = os.path.join(carpeta, categoria)
                
                if not os.path.exists(carpeta_destino):
                    os.makedirs(carpeta_destino)
                
                shutil.move(ruta_completa, os.path.join(carpeta_destino, archivo))
                print(f"Movido: {archivo} → {categoria}")

print("Organización completada")