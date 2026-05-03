import unittest

from library.models import Book, User
from library.trees import (
    ArbolBinarioBusquedaLibros,
    ArbolBinarioBusquedaUsuarios,
    ArbolCategorias,
)


class ArbolLibrosTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.arbol = ArbolBinarioBusquedaLibros()
        self.libro_b = Book("9780002", "Python", "Ana", "Tecnologia", 2, 2)
        self.libro_a = Book("9780001", "Algoritmos", "Luis", "Tecnologia", 3, 3)
        self.libro_c = Book("9780003", "Historia", "Marta", "Historia", 1, 1)

    def test_insertar_y_buscar_libro(self) -> None:
        self.arbol.insertar(self.libro_b)
        self.arbol.insertar(self.libro_a)
        encontrado = self.arbol.buscar_por_isbn("9780001")
        self.assertIsNotNone(encontrado)
        self.assertEqual(encontrado.title, "Algoritmos")

    def test_recorrido_inorden_ordenado_por_isbn(self) -> None:
        self.arbol.insertar(self.libro_b)
        self.arbol.insertar(self.libro_c)
        self.arbol.insertar(self.libro_a)
        recorrido = self.arbol.recorrido_inorden()
        self.assertEqual([libro.isbn for libro in recorrido], ["9780001", "9780002", "9780003"])

    def test_cantidad_nodos_y_altura(self) -> None:
        self.arbol.insertar(self.libro_b)
        self.arbol.insertar(self.libro_a)
        self.arbol.insertar(self.libro_c)
        self.assertEqual(self.arbol.cantidad_nodos(), 3)
        self.assertEqual(self.arbol.altura(), 2)


class ArbolUsuariosTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.arbol = ArbolBinarioBusquedaUsuarios()
        self.usuario_b = User("U002", "Maria", "maria@correo.com")
        self.usuario_a = User("U001", "Juan", "juan@correo.com")
        self.usuario_c = User("U003", "Pedro", "pedro@correo.com")

    def test_insertar_y_buscar_usuario(self) -> None:
        self.arbol.insertar(self.usuario_b)
        self.arbol.insertar(self.usuario_a)
        encontrado = self.arbol.buscar_por_id("U001")
        self.assertIsNotNone(encontrado)
        self.assertEqual(encontrado.name, "Juan")

    def test_recorrido_inorden_ordenado_por_id(self) -> None:
        self.arbol.insertar(self.usuario_b)
        self.arbol.insertar(self.usuario_c)
        self.arbol.insertar(self.usuario_a)
        recorrido = self.arbol.recorrido_inorden()
        self.assertEqual([usuario.user_id for usuario in recorrido], ["U001", "U002", "U003"])

    def test_cantidad_nodos_y_altura(self) -> None:
        self.arbol.insertar(self.usuario_b)
        self.arbol.insertar(self.usuario_a)
        self.arbol.insertar(self.usuario_c)
        self.assertEqual(self.arbol.cantidad_nodos(), 3)
        self.assertEqual(self.arbol.altura(), 2)


class ArbolCategoriasTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.arbol = ArbolCategorias()
        self.arbol.crear_categorias_base(["Tecnologia", "Literatura", "Ciencia"])
        self.libro_python = Book("9780002", "Python", "Ana", "Tecnologia", 2, 2)
        self.libro_cuento = Book("9780008", "Cuentos", "Sara", "Literatura", 1, 1)

    def test_crear_categorias(self) -> None:
        self.assertEqual(self.arbol.contar_categorias(), 3)
        self.assertIn("Tecnologia", self.arbol.obtener_categorias_disponibles())

    def test_insertar_libros_y_obtener_por_categoria(self) -> None:
        self.arbol.insertar_libro_en_categoria("Tecnologia", self.libro_python)
        self.arbol.insertar_libro_en_categoria("Literatura", self.libro_cuento)
        tecnologia = self.arbol.obtener_libros_por_categoria("Tecnologia")
        self.assertEqual(len(tecnologia), 1)
        self.assertEqual(tecnologia[0].title, "Python")

    def test_mostrar_jerarquia(self) -> None:
        self.arbol.insertar_libro_en_categoria("Tecnologia", self.libro_python)
        estructura = self.arbol.mostrar_estructura_jerarquica()
        self.assertIn("Biblioteca", estructura)
        self.assertIn("Tecnologia", estructura)
        self.assertIn("9780002 - Python", estructura)


if __name__ == "__main__":
    unittest.main()
