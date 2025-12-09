#comando para el texto: steghide extract -sf NOMBRE_DE_LA_IMAGEN_ENCONTRADA.jpg -p ""
import hashlib
import os

# El hash que nos han dado en el enunciado
HASH_OBJETIVO = "e5ed313192776744b9b93b1320b5e268"

def calcular_md5(ruta_archivo):
    hash_md5 = hashlib.md5()
    try:
        with open(ruta_archivo, "rb") as f:
            # Leemos el archivo por trozos para no saturar la memoria
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except IsADirectoryError:
        return None

def buscar_archivo():
    print(f"Buscando archivo con MD5: {HASH_OBJETIVO} ...")
    encontrado = False
    
    # Recorremos todos los archivos del directorio actual
    for archivo in os.listdir("."):
        # Ignoramos el propio script de python
        if archivo == os.path.basename(__file__):
            continue
            
        md5_actual = calcular_md5(archivo)
        
        if md5_actual == HASH_OBJETIVO:
            print("\n" + "="*40)
            print(f"¡ENCONTRADO!")
            print(f"El archivo es: {archivo}")
            print("="*40 + "\n")
            encontrado = True
            break
            
    if not encontrado:
        print("No se encontró ningún archivo con ese hash en esta carpeta.")

if __name__ == "__main__":
    buscar_archivo()
