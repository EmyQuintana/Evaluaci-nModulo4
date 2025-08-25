class Libro:
    def __init__(self, titulo, autor, año, estado="disponible"):
        self._titulo = titulo
        self._autor = autor
        self._año = año
        self._estado = estado
    
    def get_titulo(self):
        return self._titulo

    def get_autor(self):
        return self._autor
    
    def get_estado(self):
        return self._estado

    def set_estado(self, nuevo_estado):
        self._estado = nuevo_estado
    
    def __str__(self):
        return f"Título: {self._titulo}, Autor: {self._autor}, Año: {self._año}, Estado: {self._estado}"

class LibroDigital(Libro):
    def __init__(self, titulo, autor, año, formato, estado="disponible"):
        super().__init__(titulo, autor, año, estado)
        self._formato = formato
    
    def __str__(self):
        return f"Título: {self._titulo}, Autor: {self._autor}, Año: {self._año}, Formato: {self._formato}, Estado: {self._estado}"