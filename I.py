"""Manejo de archivos"""

# Este codigo esta basado en Windows, no se si sea funcional para otros sistemas.

line = "-"*75
print(f"{line}\n                                Archivos\n{line}\n")

Nombre = "Nombre: Allan Alberto Mendez Contreras"
Matricula = "Matricula: 2025-0295"
Correo = "Correo: allanalbertomendezcontreras@gmail.com"
Telefono = "Telefono: 829-395-2964"

def menu():
    print("""1. Crear archivo (txt)
2. Guardar registro
3. Leer archivo
4. Actualizar nombre
5. Cerrar\n""")
def creacion():
    nv = input("Ingrese el nombre del nuevo archivo: ")
    rt = input("\nIngrese la ruta donde desea crearlo.\n\n> ")
    print()
    try:
        with open(fr"{rt + "//" + nv + ".txt"}", "w", encoding="UTF-8"):
            print(f"Archivo creado con exito!\nRuta: {rt+nv}")
            enter = input("\nAccion finalizada!\n\nDesea volver al menu?\n(Presione enter)")
    except Exception as p:
        print(f"Error: {p}")
        exit()
def guardar_registro():
    rt = input("Ingrese la ruta del archivo al que desea acceder\n\n> ")
    if rt[-1] == "t":
        if rt[-2] == "x":
            if rt[-3] == "t":
                pass
    else:
        rt = rt + ".txt"
    try:
        with open(fr"{rt}", "w", encoding='utf-8') as f:
            enter = input("Esta accion sobreescribira el archivo, desea continuar?\n(Presione enter)")
            tx = input("\nIngrese el nuevo contenido del archivo\n\n> ")
            f.write(f"{Nombre}\n{Matricula}\n{Correo}\n{Telefono}\n{line}\n{tx}")
            enter = input("\nAccion finalizada!\n\nDesea volver al menu?\n(Presione enter)")
    except Exception as p:
        print(f"Error: {p}")
        exit()
def leer_archivo():
    rt = input("\nIngrese la ruta del archivo que desea leer:\n\n> ")
    try: 
        with open(fr"{rt}", "r", encoding="utf-8") as f:
            cont = f.read()
            print(f"\n{cont}")
            enter = input("\nPara volver al menu presione enter. ")
    except Exception as p:
        print(f"Error: {p}")
def actualizar_nombre():
    rt = input("Ingrese la ruta del archivo al que desea acceder:\n\n> ")
    try: 
        with open(fr"{rt}", "r+", encoding="utf-8") as f:
            cont = f.read()
            print("\nSe accedio al archivo!\n")
            name = input("Que valor desea cambiar?\n\n> ")
            new = input("Ingresa el valor nuevo\n\n> ")
            cont = cont.replace(name, new)
        with open(fr"{rt}", "r+", encoding="utf-8") as f:
            f.write(cont)
            print("\nValor reemplazado!")
            enter = input("\nPara volver al menu presione enter. ")
    except Exception as p:
        print(f"Error: {p}")
while True:
    menu()
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == "1":
        creacion()
    elif opcion == "2":
        guardar_registro()
    elif opcion == "3":
        leer_archivo()
    elif opcion == "4":
        actualizar_nombre()
    elif opcion == "5":
        print(f"\nPrograma finalzado.\n\n{line}\n{Nombre}\n{Matricula}\n{Correo}\n{Telefono}\n{line}")
        break
    else:
        print("Opcion invalida.\n")
        continue