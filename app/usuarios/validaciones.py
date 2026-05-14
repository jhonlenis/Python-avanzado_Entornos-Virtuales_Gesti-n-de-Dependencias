"""
validaciones.py
---------------
Módulo encargado de validar los datos de entrada del sistema.
Contiene funciones para validar nombres, edades y correos
antes de registrar o procesar usuarios.
"""


class ErrorValidacion(Exception):
    """Excepción personalizada para errores de validación de datos."""
    pass


def validar_nombre(nombre: str) -> str:
    nombre = nombre.strip()

    if not nombre:
        raise ErrorValidacion("El nombre no puede estar vacío.")

    if len(nombre) < 2:
        raise ErrorValidacion("El nombre debe tener al menos 2 caracteres.")

    if not all(c.isalpha() or c.isspace() for c in nombre):
        raise ErrorValidacion("El nombre solo puede contener letras y espacios.")

    return nombre.title()


def validar_edad(edad_str: str) -> int:
    try:
        edad = int(edad_str)
    except ValueError:
        raise ErrorValidacion("La edad debe ser un número entero.")

    if edad < 0:
        raise ErrorValidacion("La edad no puede ser negativa.")

    if edad > 120:
        raise ErrorValidacion("La edad ingresada no es válida (máximo 120).")

    return edad


def validar_correo(correo: str) -> str:
    correo = correo.strip().lower()

    if not correo:
        raise ErrorValidacion("El correo no puede estar vacío.")

    if "@" not in correo or "." not in correo.split("@")[-1]:
        raise ErrorValidacion("El formato del correo no es válido (ejemplo: usuario@correo.com).")

    return correo
