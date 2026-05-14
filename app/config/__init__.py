"""
Paquete 'config'
----------------
Contiene la configuración del sistema.
- settings: Carga de variables de entorno con python-dotenv.
"""

from app.config.settings import obtener_configuracion

__all__ = ["obtener_configuracion"]
