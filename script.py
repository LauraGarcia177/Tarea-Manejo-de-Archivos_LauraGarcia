#Laura Valentina Garcia Santos
#Tarea-Manejo de Archivos



#Ejercicio N°1

def ingresar_paciente():
    nombre = input("Ingrese nombre: ")
    apellido = input("Ingrese apellido: ")

    # Validar edad numérica
    while True:
        edad = input("Ingrese edad: ")
        if edad.isdigit():
            edad = int(edad)
            break
        else:
            print("Error: la edad debe ser un número entero.")

    # Contar registros existentes
    try:
        with open("salida.txt", "r") as archivo:
            lineas = archivo.readlines()
            id_paciente = len(lineas) + 1
    except FileNotFoundError:
        id_paciente = 1

    # Guardar en archivo
    with open("salida.txt", "a") as archivo:
        archivo.write(f"{id_paciente} | {nombre} | {apellido} | {edad} |\n")

    print("Paciente guardado correctamente.\n")


def ver_pacientes():
    try:
        with open("salida.txt", "r") as archivo:
            contenido = archivo.read()
            print("\n--- LISTA DE PACIENTES ---")
            print(contenido)
    except FileNotFoundError:
        print("El archivo no existe.\n")


def menu():
    while True:
        print("===== MENÚ =====")
        print("1. Ingresar información de paciente")
        print("2. Ver información en archivo")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ingresar_paciente()
        elif opcion == "2":
            ver_pacientes()
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida\n")


menu()


# Ejercicio 2 
import os
import re

input_folder = "patients"
output_folder = "his"
output_file = os.path.join(output_folder, "hce.txt")

os.makedirs(output_folder, exist_ok=True)

def extraer_datos(filepath):
    try:
        with open(filepath, "r", encoding="latin-1") as file:
            for line in file:
                if "3O|" in line:
                    line = line.replace("Â¬", "").strip()
                    campos = line.split("|")

                    if len(campos) < 8:
                        return None

                    # Nombre
                    nombre_completo = campos[4].replace("^", "").strip()
                    partes = nombre_completo.split()

                    nombre = partes[0] if len(partes) > 0 else ""
                    apellido = " ".join(partes[1:]) if len(partes) > 1 else ""

                    # Fecha
                    fecha_match = re.search(r"(\\d{8})", campos[3])
                    fecha = fecha_match.group(1) if fecha_match else ""
                    
                    return {
                        "Id": campos[5] if len(campos) > 5 else "",
                        "Nombre": nombre,
                        "Apellido": apellido,
                        "Edad": campos[7] if len(campos) > 7 else "",
                        "Género": campos[-1] if len(campos) > 0 else "",
                        "FechaNacimiento": fecha,
                        "EPS": campos[6] if len(campos) > 6 else ""
                    }
    except:
        return None

    return None
with open(output_file, "w", encoding="utf-8") as out:
    out.write("|Id|Nombre|Apellido|Edad|Género|FechaNacimiento|EPS|\n")

    for archivo in os.listdir(input_folder):
        if archivo.endswith(".txt"):
            ruta = os.path.join(input_folder, archivo)
            datos = extraer_datos(ruta)

            if datos:
                out.write(
                    f"|{datos['Id']}|{datos['Nombre']}|{datos['Apellido']}|"
                    f"{datos['Edad']}|{datos['Género']}|"
                    f"{datos['FechaNacimiento']}|{datos['EPS']}|\n"
                )
            else:
                print(f" No se pudo procesar: {archivo}")

print(" Proceso terminado.")


