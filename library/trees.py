from __future__ import annotations

from dataclasses import dataclass, field

from library.models import Book, User


@dataclass
class NodoLibro:
    libro: Book
    izquierdo: NodoLibro | None = None
    derecho: NodoLibro | None = None


class ArbolBinarioBusquedaLibros:
    def __init__(self) -> None:
        self.raiz: NodoLibro | None = None

    def esta_vacio(self) -> bool:
        return self.raiz is None

    def insertar(self, libro: Book) -> None:
        self.raiz = self._insertar(self.raiz, libro)

    def _insertar(self, nodo: NodoLibro | None, libro: Book) -> NodoLibro:
        if nodo is None:
            return NodoLibro(libro)
        if libro.isbn < nodo.libro.isbn:
            nodo.izquierdo = self._insertar(nodo.izquierdo, libro)
        elif libro.isbn > nodo.libro.isbn:
            nodo.derecho = self._insertar(nodo.derecho, libro)
        else:
            nodo.libro = libro
        return nodo

    def buscar_por_isbn(self, isbn: str) -> Book | None:
        nodo = self._buscar(self.raiz, isbn)
        return None if nodo is None else nodo.libro

    def _buscar(self, nodo: NodoLibro | None, isbn: str) -> NodoLibro | None:
        if nodo is None:
            return None
        if isbn == nodo.libro.isbn:
            return nodo
        if isbn < nodo.libro.isbn:
            return self._buscar(nodo.izquierdo, isbn)
        return self._buscar(nodo.derecho, isbn)

    def eliminar_por_isbn(self, isbn: str) -> bool:
        self.raiz, eliminado = self._eliminar(self.raiz, isbn)
        return eliminado

    def _eliminar(self, nodo: NodoLibro | None, isbn: str) -> tuple[NodoLibro | None, bool]:
        if nodo is None:
            return None, False
        if isbn < nodo.libro.isbn:
            nodo.izquierdo, eliminado = self._eliminar(nodo.izquierdo, isbn)
            return nodo, eliminado
        if isbn > nodo.libro.isbn:
            nodo.derecho, eliminado = self._eliminar(nodo.derecho, isbn)
            return nodo, eliminado

        if nodo.izquierdo is None:
            return nodo.derecho, True
        if nodo.derecho is None:
            return nodo.izquierdo, True

        sucesor = self._minimo(nodo.derecho)
        nodo.libro = sucesor.libro
        nodo.derecho, _ = self._eliminar(nodo.derecho, sucesor.libro.isbn)
        return nodo, True

    def _minimo(self, nodo: NodoLibro) -> NodoLibro:
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual

    def recorrido_inorden(self) -> list[Book]:
        resultado: list[Book] = []
        self._inorden(self.raiz, resultado)
        return resultado

    def _inorden(self, nodo: NodoLibro | None, resultado: list[Book]) -> None:
        if nodo is None:
            return
        self._inorden(nodo.izquierdo, resultado)
        resultado.append(nodo.libro)
        self._inorden(nodo.derecho, resultado)

    def recorrido_preorden(self) -> list[Book]:
        resultado: list[Book] = []
        self._preorden(self.raiz, resultado)
        return resultado

    def _preorden(self, nodo: NodoLibro | None, resultado: list[Book]) -> None:
        if nodo is None:
            return
        resultado.append(nodo.libro)
        self._preorden(nodo.izquierdo, resultado)
        self._preorden(nodo.derecho, resultado)

    def recorrido_postorden(self) -> list[Book]:
        resultado: list[Book] = []
        self._postorden(self.raiz, resultado)
        return resultado

    def _postorden(self, nodo: NodoLibro | None, resultado: list[Book]) -> None:
        if nodo is None:
            return
        self._postorden(nodo.izquierdo, resultado)
        self._postorden(nodo.derecho, resultado)
        resultado.append(nodo.libro)

    def altura(self) -> int:
        return self._altura(self.raiz)

    def _altura(self, nodo: NodoLibro | None) -> int:
        if nodo is None:
            return 0
        return 1 + max(self._altura(nodo.izquierdo), self._altura(nodo.derecho))

    def cantidad_nodos(self) -> int:
        return self._cantidad_nodos(self.raiz)

    def _cantidad_nodos(self, nodo: NodoLibro | None) -> int:
        if nodo is None:
            return 0
        return 1 + self._cantidad_nodos(nodo.izquierdo) + self._cantidad_nodos(nodo.derecho)


@dataclass
class NodoUsuario:
    usuario: User
    izquierdo: NodoUsuario | None = None
    derecho: NodoUsuario | None = None


class ArbolBinarioBusquedaUsuarios:
    def __init__(self) -> None:
        self.raiz: NodoUsuario | None = None

    def esta_vacio(self) -> bool:
        return self.raiz is None

    def insertar(self, usuario: User) -> None:
        self.raiz = self._insertar(self.raiz, usuario)

    def _insertar(self, nodo: NodoUsuario | None, usuario: User) -> NodoUsuario:
        if nodo is None:
            return NodoUsuario(usuario)
        if usuario.user_id < nodo.usuario.user_id:
            nodo.izquierdo = self._insertar(nodo.izquierdo, usuario)
        elif usuario.user_id > nodo.usuario.user_id:
            nodo.derecho = self._insertar(nodo.derecho, usuario)
        else:
            nodo.usuario = usuario
        return nodo

    def buscar_por_id(self, id_usuario: str) -> User | None:
        nodo = self._buscar(self.raiz, id_usuario)
        return None if nodo is None else nodo.usuario

    def _buscar(self, nodo: NodoUsuario | None, id_usuario: str) -> NodoUsuario | None:
        if nodo is None:
            return None
        if id_usuario == nodo.usuario.user_id:
            return nodo
        if id_usuario < nodo.usuario.user_id:
            return self._buscar(nodo.izquierdo, id_usuario)
        return self._buscar(nodo.derecho, id_usuario)

    def eliminar_por_id(self, id_usuario: str) -> bool:
        self.raiz, eliminado = self._eliminar(self.raiz, id_usuario)
        return eliminado

    def _eliminar(self, nodo: NodoUsuario | None, id_usuario: str) -> tuple[NodoUsuario | None, bool]:
        if nodo is None:
            return None, False
        if id_usuario < nodo.usuario.user_id:
            nodo.izquierdo, eliminado = self._eliminar(nodo.izquierdo, id_usuario)
            return nodo, eliminado
        if id_usuario > nodo.usuario.user_id:
            nodo.derecho, eliminado = self._eliminar(nodo.derecho, id_usuario)
            return nodo, eliminado

        if nodo.izquierdo is None:
            return nodo.derecho, True
        if nodo.derecho is None:
            return nodo.izquierdo, True

        sucesor = self._minimo(nodo.derecho)
        nodo.usuario = sucesor.usuario
        nodo.derecho, _ = self._eliminar(nodo.derecho, sucesor.usuario.user_id)
        return nodo, True

    def _minimo(self, nodo: NodoUsuario) -> NodoUsuario:
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual

    def recorrido_inorden(self) -> list[User]:
        resultado: list[User] = []
        self._inorden(self.raiz, resultado)
        return resultado

    def _inorden(self, nodo: NodoUsuario | None, resultado: list[User]) -> None:
        if nodo is None:
            return
        self._inorden(nodo.izquierdo, resultado)
        resultado.append(nodo.usuario)
        self._inorden(nodo.derecho, resultado)

    def recorrido_preorden(self) -> list[User]:
        resultado: list[User] = []
        self._preorden(self.raiz, resultado)
        return resultado

    def _preorden(self, nodo: NodoUsuario | None, resultado: list[User]) -> None:
        if nodo is None:
            return
        resultado.append(nodo.usuario)
        self._preorden(nodo.izquierdo, resultado)
        self._preorden(nodo.derecho, resultado)

    def recorrido_postorden(self) -> list[User]:
        resultado: list[User] = []
        self._postorden(self.raiz, resultado)
        return resultado

    def _postorden(self, nodo: NodoUsuario | None, resultado: list[User]) -> None:
        if nodo is None:
            return
        self._postorden(nodo.izquierdo, resultado)
        self._postorden(nodo.derecho, resultado)
        resultado.append(nodo.usuario)

    def altura(self) -> int:
        return self._altura(self.raiz)

    def _altura(self, nodo: NodoUsuario | None) -> int:
        if nodo is None:
            return 0
        return 1 + max(self._altura(nodo.izquierdo), self._altura(nodo.derecho))

    def cantidad_nodos(self) -> int:
        return self._cantidad_nodos(self.raiz)

    def _cantidad_nodos(self, nodo: NodoUsuario | None) -> int:
        if nodo is None:
            return 0
        return 1 + self._cantidad_nodos(nodo.izquierdo) + self._cantidad_nodos(nodo.derecho)


@dataclass
class NodoCategoria:
    nombre: str
    libros: list[Book] = field(default_factory=list)
    hijos: list[NodoCategoria] = field(default_factory=list)


class ArbolCategorias:
    def __init__(self) -> None:
        self.raiz = NodoCategoria("Biblioteca")

    def crear_categorias_base(self, categorias: list[str]) -> None:
        existentes = {hijo.nombre for hijo in self.raiz.hijos}
        for categoria in categorias:
            if categoria not in existentes:
                self.raiz.hijos.append(NodoCategoria(categoria))

    def insertar_libro_en_categoria(self, categoria: str, libro: Book) -> None:
        nodo = self._buscar_categoria(categoria)
        if nodo is None:
            nodo = NodoCategoria(categoria)
            self.raiz.hijos.append(nodo)
        if all(item.isbn != libro.isbn for item in nodo.libros):
            nodo.libros.append(libro)

    def obtener_libros_por_categoria(self, categoria: str) -> list[Book]:
        nodo = self._buscar_categoria(categoria)
        return [] if nodo is None else list(nodo.libros)

    def mostrar_estructura_jerarquica(self) -> str:
        lineas = [self.raiz.nombre]
        for hijo in sorted(self.raiz.hijos, key=lambda item: item.nombre):
            lineas.append(f"  |- {hijo.nombre}")
            for libro in sorted(hijo.libros, key=lambda item: item.isbn):
                lineas.append(f"     * {libro.isbn} - {libro.title}")
        return "\n".join(lineas)

    def contar_categorias(self) -> int:
        return len(self.raiz.hijos)

    def contar_libros_por_categoria(self) -> dict[str, int]:
        return {hijo.nombre: len(hijo.libros) for hijo in sorted(self.raiz.hijos, key=lambda item: item.nombre)}

    def obtener_categorias_disponibles(self) -> list[str]:
        return [hijo.nombre for hijo in sorted(self.raiz.hijos, key=lambda item: item.nombre)]

    def obtener_resumen_categorias(self) -> dict[str, list[Book]]:
        return {hijo.nombre: list(hijo.libros) for hijo in sorted(self.raiz.hijos, key=lambda item: item.nombre)}

    def _buscar_categoria(self, nombre: str) -> NodoCategoria | None:
        for hijo in self.raiz.hijos:
            if hijo.nombre == nombre:
                return hijo
        return None
