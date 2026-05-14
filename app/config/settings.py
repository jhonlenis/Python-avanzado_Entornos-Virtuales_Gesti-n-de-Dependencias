"""
settings.py
-----------
Módulo de configuración del sistema.
Carga las variables de entorno definidas en el archivo .env
utilizando la librería python-dotenv.
"""

import os
from dotenv import load_dotenv

# Cargar variables desde el archivo .env
load_dotenv()


def obtener_configuracion() -> dict:
    """
    Lee y retorna las variables de entorno del sistema.

    Returns:
        dict: Diccionario con la configuración cargada desde .env
    """
    return {
        "app_name": os.getenv("APP_NAME", "Sistema Usuarios"),
        "app_version": os.getenv("APP_VERSION", "1.0"),
        "admin_user": os.getenv("ADMIN_USER", "admin"),
    }
