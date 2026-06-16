import os

ARCHIVO = "clientes_el_buen_sabor.txt"

def inicializar_archivo():
    """Crea el archivo con un encabezado si no existe."""
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, 'w', encoding='utf-8') as f:
            f.write("DNI,Nombre,Correo\n")

def registrar_cliente(dni, nombre, correo):
    """Guarda un nuevo cliente en el archivo de texto."""
    with open(ARCHIVO, 'a', encoding='utf-8') as f:
        f.write(f"{dni},{nombre},{correo}\n")
    print(f"✅ Cliente '{nombre}' registrado con éxito.")

def mostrar_clientes():
    """Lee el archivo y muestra todos los clientes registrados."""
    if not os.path.exists(ARCHIVO):
        print("No hay clientes registrados en el sistema.")
        return
        
    print("\n--- REGISTRO COMPLETO DE CLIENTES ---")
    with open(ARCHIVO, 'r', encoding='utf-8') as f:
        lineas = f.readlines()
        if len(lineas) <= 1:
            print("El registro está vacío.")
        else:
            for linea in lineas[1:]: # Saltamos la primera línea (encabezado)
                datos = linea.strip().split(',')
                if len(datos) == 3:
                    print(f"DNI: {datos[0]} | Nombre: {datos[1]} | Correo: {datos[2]}")
    print("-------------------------------------")

def buscar_cliente(dni_buscado):
    """Busca un cliente específico utilizando su DNI."""
    encontrado = False
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
            for linea in lineas[1:]:
                datos = linea.strip().split(',')
                if len(datos) == 3 and datos[0] == dni_buscado:
                    print(f"🔍 Cliente encontrado: {datos[1]} (Correo: {datos[2]})")
                    encontrado = True
                    break
                    
    if not encontrado:
        print("❌ Cliente no encontrado en la base de datos.")