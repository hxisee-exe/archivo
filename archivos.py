"""Crea un programa de python que permita crear, leer y actualizar archivos de texto. El archivo debe tener la siguiente estructura: NOMBRE: XXXXX MATRÍCULA: XXXXXX CORREO: XXXXXX TELÉFONO: XXXXXXX Crea un menú de opciones con las siguientes opciones: crear archivo guardar registros leer archivo nombre (permite escribir un nombre y actualizar lo buscado en el archivo para reemplazarlo con otro valor) cerrar"""

import os

arch = None

def crear():
    global arch
    n = input("Nombre del archivo: ")
    archivo = f"{n}.txt"
    open(archivo, 'w').close()
    print(f"Archivo '{arch}' creado.")

def guardar():
    if not arch:
        print("Crea un archivo primero.")
        return
    
    with open(archivo, 'a') as f:
        while True:
            nom = input("\nNOMBRE (Enter para salir): ")
            if not nom:
                break
            mat = input("MATRÍCULA: ")
            cor = input("CORREO: ")
            tel = input("TELÉFONO: ")
            
            f.write(f"NOMBRE: {nombre}\nMATRÍCULA: {matricula}\nCORREO: {correo}\nTELÉFONO: {telefono}\n---\n")
            print("Guardado.")

def leer():
    if not archivo:
        print("Crea un archivo primero.")
        return
    
    with open(archivo, 'r') as f:
        print(f.read())

def actualizar():
    if not archivo:
        print("Crea un archivo primero.")
        return
    
    buscar = input("Nombre a buscar: ")
    
    with open(archivo, 'r') as f:
        lin = f.readlines()
    
    for i in range(len(lin)):
        if "NOMBRE:" in lin[i] and buscar.lower() in lin[i].lower():
            print("\nEncontrado:")
            print(lin[i] + lin[i+1] + lin[i+2] + lin[i+3])
            
            if input("Actualizar? (s/n): ").lower() == 's':
                lin[i] = f"NOMBRE: {input('Nuevo NOMBRE: ')}\n"
                lin[i+1] = f"MATRÍCULA: {input('Nueva MATRÍCULA: ')}\n"
                lin[i+2] = f"CORREO: {input('Nuevo CORREO: ')}\n"
                lin[i+3] = f"TELÉFONO: {input('Nuevo TELÉFONO: ')}\n"
                
                with open(arch, 'w') as f:
                    f.writelines(lin)
                print("Actualizado.")
            return
    
    print("No encontrado.")

while True:
    print("\n1. Crear archivo\n2. Guardar registros\n3. Leer archivo\n4. Actualizar por nombre\n5. Cerrar")
    op = input("Opción: ")
    
    if op == '1':
        crear()
    elif op == '2':
        guardar()
    elif op == '3':
        leer()
    elif op == '4':
        actualizar()
    elif op == '5':
        break
