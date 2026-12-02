"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:
    """Representa un libro dentro del catálogo de la biblioteca."""

    def __init__(self, titulo: str, autor: str, anio: int):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self) -> bool:
        """Marca el libro como prestado si está disponible."""
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self) -> None:
        """Marca el libro como disponible nuevamente."""
        self._disponible = True

    def mostrar_info(self) -> str:
        """Devuelve una cadena con el título, autor y estado del libro."""
        estado = "Disponible" if self._disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}"


class Biblioteca:
    """Gestiona una colección de objetos Libro."""

    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro: Libro) -> None:
        """Añade un objeto Libro al catálogo."""
        if isinstance(libro, Libro):
            self.libros.append(libro)
        else:
            raise TypeError("Solo se pueden agregar instancias de la clase Libro.")

    def buscar_por_titulo(self, titulo: str):
        """Busca un libro por título y devuelve el objeto Libro o None si no existe."""
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self):
        disponibles[]
        for libro in self.libro:
            if libro in seelf.libro:
                disponible.append(libro)
        return disponible   
    
    def prestar_por_titulo(self, titulo)
        libro = self.buscar_por_titulo(titulo)
        if libro is none
            return false

        if libro.prestar() == true
            return true
        return false



if __name__ == "__main__":
    # a. Crea una Biblioteca y tres objetos Libro diferentes
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)

    # b. Agrega los tres libros al catálogo
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)
    print("b. Tres libros agregados al catálogo correctamente.\n")

    # c. Busca un libro por su título, verifica que fue encontrado y muestra su información
    titulo_buscado = "1984"
    libro_encontrado = biblioteca.buscar_por_titulo(titulo_buscado)
    assert libro_encontrado is not None, "El libro debería haberse encontrado."
    print(f"c. Libro encontrado: {libro_encontrado.mostrar_info()}")

    # d. Préstalo, muestra nuevamente la información y comprueba que cambió a «Prestado»
    prestamo_exitoso = libro_encontrado.prestar()
    assert prestamo_exitoso is True, "El primer préstamo debió realizarse."
    info_prestado = libro_encontrado.mostrar_info()
    assert "Prestado" in info_prestado, "El estado debe ser 'Prestado'."
    print(f"d. Tras prestarlo: {info_prestado}")

    # e. Intenta prestarlo otra vez: no debe producirse un segundo préstamo
    segundo_prestamo = libro_encontrado.prestar()
    assert segundo_prestamo is False, "No se debe permitir un segundo préstamo."
    assert "Prestado" in libro_encontrado.mostrar_info()
    print(f"e. Segundo intento de préstamo rechazado (prestado={segundo_prestamo}). Estado actual: {libro_encontrado.mostrar_info()}")

    # f. Devuélvelo y comprueba que su estado es «Disponible»
    libro_encontrado.devolver()
    info_devuelto = libro_encontrado.mostrar_info()
    assert "Disponible" in info_devuelto, "El estado debe volver a ser 'Disponible'."
    print(f"f. Tras devolverlo: {info_devuelto}")

    # g. Busca un título inexistente y comprueba que se obtiene None
    libro_inexistente = biblioteca.buscar_por_titulo("Don Quijote de la Mancha")
    assert libro_inexistente is None, "La búsqueda de un libro inexistente debe devolver None."
    print(f"g. Búsqueda de título inexistente: {libro_inexistente}")