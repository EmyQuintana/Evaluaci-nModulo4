from libro import Libro, LibroDigital

class Biblioteca:
    def __init__(self, archivo_libros="biblioteca.txt"):
        self.archivo_libros = archivo_libros
        self.lista_libros = self.cargar_libros()

    def agregar_libro(self, libro):
        self.lista_libros.append(libro)
        print(f"Libro '{libro.get_titulo()}' agregado.")

    def eliminar_libro(self, titulo):
        try:
            libro_a_eliminar = self.buscar_libro(titulo)
            if libro_a_eliminar:
                self.lista_libros.remove(libro_a_eliminar)
                print(f"Libro '{titulo}' eliminado.")
            else:
                raise ValueError("El libro no se encuentra en la biblioteca.")
        except ValueError as e:
            print(f"Error: {e}")

    def listar_libros_disponibles(self):
        print("\n--- Libros Disponibles ---")
        disponibles = [libro for libro in self.lista_libros if libro.get_estado() == "disponible"]
        if not disponibles:
            print("No hay libros disponibles.")
        else:
            for libro in disponibles:
                print(libro)

    def buscar_libro(self, titulo):
        for libro in self.lista_libros:
            if libro.get_titulo().lower() == titulo.lower():
                return libro
        return None

    def marcar_como_prestado(self, titulo):
        try:
            libro = self.buscar_libro(titulo)
            if libro and libro.get_estado() == "disponible":
                libro.set_estado("prestado")
                print(f"Libro '{titulo}' marcado como prestado.")
            elif libro and libro.get_estado() == "prestado":
                raise ValueError("El libro ya está prestado.")
            else:
                raise ValueError("El libro no se encuentra en la biblioteca.")
        except ValueError as e:
            print(f"Error: {e}")

    def devolver_libro(self, titulo):
        try:
            libro = self.buscar_libro(titulo)
            if libro and libro.get_estado() == "prestado":
                libro.set_estado("disponible")
                print(f"Libro '{titulo}' devuelto.")
            elif libro and libro.get_estado() == "disponible":
                raise ValueError("El libro ya está disponible.")
            else:
                raise ValueError("El libro no se encuentra en la biblioteca.")
        except ValueError as e:
            print(f"Error: {e}")

    def cargar_libros(self):
        lista_cargada = []
        try:
            with open(self.archivo_libros, 'r') as f:
                for linea in f:
                    atributos = linea.strip().split(';')
                    if len(atributos) == 5:
                        lista_cargada.append(LibroDigital(atributos[0], atributos[1], atributos[2], atributos[3], atributos[4]))
                    else:
                        lista_cargada.append(Libro(atributos[0], atributos[1], atributos[2], atributos[3]))
            return lista_cargada
        except FileNotFoundError:
            return []  
                
    def guardar_libros(self):
        with open(self.archivo_libros, 'w') as f:
            for libro in self.lista_libros:
                if isinstance(libro, LibroDigital):
                    linea = f"{libro.get_titulo()}; {libro.get_autor()}; {libro._año}; {libro._formato}; {libro.get_estado()}\n"
                else:
                    linea = f"{libro.get_titulo()}; {libro.get_autor()}; {libro._año}; {libro.get_estado()}\n"
                f.write(linea)                 