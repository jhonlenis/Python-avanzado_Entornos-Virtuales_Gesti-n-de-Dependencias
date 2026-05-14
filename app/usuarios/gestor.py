"""
gestor.py
---------
Módulo principal de gestión de usuarios del sistema.
Permite registrar, listar y buscar usuarios usando
estructuras de datos en memoria.
"""

from app.usuarios.validaciones import validar_nombre, validar_edad, validar_correo, ErrorValidacion


# Almacenamiento en memoria de usuarios registrados
_usuarios: list[dict] = []


def registrar_usuario(nombre: str, edad: str, correo: str) -> dict:
    nombre_valido = validar_nombre(nombre)
    edad_valida = validar_edad(edad)
    correo_valido = validar_correo(correo)

    # Verificar si el correo ya existe
    for u in _usuarios:
        if u["correo"] == correo_valido:
            raise ValueError(f"El correo '{correo_valido}' ya está registrado.")

    usuario = {
        "id": len(_usuarios) + 1,
        "nombre": nombre_valido,
        "edad": edad_valida,
        "correo": correo_valido,
    }
    _usuarios.append(usuario)
    return usuario


def listar_usuarios() -> list[dict]:
    return list(_usuarios)


def buscar_usuario(termino: str) -> list[dict]:
    termino = termino.strip().lower()
    resultados = [
        u for u in _usuarios
        if termino in u["nombre"].lower() or termino in u["correo"]
    ]
    return resultados
