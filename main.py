import gestor_clientes

def main():
    # Aseguramos que el archivo base exista antes de empezar
    gestor_clientes.inicializar_archivo()
    
    while True:
        print("\n=== RESTAURANTE EL BUEN SABOR ===")
        print("1. Registrar nuevo cliente")
        print("2. Mostrar registro completo de clientes")
        print("3. Buscar cliente por DNI")
        print("4. Salir del sistema")
        print("=================================")
        
        opcion = input("Seleccione una opción (1-4): ")
        
        if opcion == '1':
            print("\n--- NUEVO REGISTRO ---")
            dni = input("Ingrese el DNI: ")
            nombre = input("Ingrese el Nombre: ")
            correo = input("Ingrese el Correo: ")
            gestor_clientes.registrar_cliente(dni, nombre, correo)
            
        elif opcion == '2':
            gestor_clientes.mostrar_clientes()
            
        elif opcion == '3':
            print("\n--- BÚSQUEDA ---")
            dni = input("Ingrese el DNI a buscar: ")
            gestor_clientes.buscar_cliente(dni)
            
        elif opcion == '4':
            print("\nSaliendo del sistema de gestión... ¡Hasta pronto!")
            break
            
        else:
            print("\n⚠️ Opción no válida. Por favor, intente nuevamente.")

if __name__ == "__main__":
    main()