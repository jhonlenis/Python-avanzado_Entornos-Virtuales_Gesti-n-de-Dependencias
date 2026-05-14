"""
Paquete 'usuarios'
------------------
Contiene los módulos de gestión y validación de usuarios:
- gestor:       Registro, listado y búsqueda de usuarios.
- validaciones: Validación de nombres, edades y correos.
"""

from app.usuarios.gestor import registrar_usuario, listar_usuarios, buscar_usuario
from app.usuarios.validaciones import ErrorValidacion

__all__ = [
    "registrar_usuario",
    "listar_usuarios",
    "buscar_usuario",
    "ErrorValidacion",
]
