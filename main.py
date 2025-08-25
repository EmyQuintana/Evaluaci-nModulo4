from biblioteca import Biblioteca
from libro import Libro, LibroDigital

def mostrar_menu():
    print("\n--- Gestor de Biblioteca ---")
    print("1. Agregar libro")
    print("2. Eliminar libro")
    print("3. Ver todos los libros disponibles")
    print("4. Buscar libro")
    print("5. Marcar libro como prestado")
    print("6. Devolver libro")
    print("7. Salir")

def main():
    biblioteca = Biblioteca()
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == '1':
            while True: 
                titulo = input("Título del libro: ")
                autor = input("Autor del libro: ")
                año = input("Año de publicación: ")
                tipo = input("¿Es un libro digital? (s/n): ").lower()
                
                if tipo == 's':
                    formato = input("Formato (PDF, ePub, etc.): ")
                    nuevo_libro = LibroDigital(titulo, autor, año, formato)
                else:
                    nuevo_libro = Libro(titulo, autor, año)
                
                biblioteca.agregar_libro(nuevo_libro)

                subopcion = input("¿Qué deseas hacer? (1) Agregar otro libro, (2) Volver al menú principal: ") #submenu
                if subopcion == '2':
                    break 
            
        elif opcion == '2':
            titulo = input("Título del libro a eliminar: ")
            biblioteca.eliminar_libro(titulo)
        
        elif opcion == '3':
            biblioteca.listar_libros_disponibles()

        elif opcion == '4':
            titulo = input("Título del libro a buscar: ")
            libro_encontrado = biblioteca.buscar_libro(titulo)
            if libro_encontrado:
                print("\nLibro encontrado:")
                print(libro_encontrado)
            else:
                print("El libro no se encuentra en la biblioteca.")

        elif opcion == '5':
            titulo = input("Título del libro a marcar como prestado: ")
            biblioteca.marcar_como_prestado(titulo)

        elif opcion == '6':
            titulo = input("Título del libro a devolver: ")
            biblioteca.devolver_libro(titulo)

        elif opcion == '7':
            biblioteca.guardar_libros()
            print("Guardando cambios y saliendo del programa. ¡Hasta pronto!")
            break
        
        else:
            print("Opción no válida. Por favor, elige una opción del 1 al 7.")

if __name__ == "__main__":
    main()
