"""
main.py
-------
Punto de entrada principal del Sistema Modular de Gestión de Usuarios.
Presenta un menú interactivo en consola para registrar, listar y buscar usuarios.
"""

from app.config.settings import obtener_configuracion
from app.usuarios.gestor import registrar_usuario, listar_usuarios, buscar_usuario
from app.usuarios.validaciones import ErrorValidacion


def mostrar_encabezado(config: dict) -> None:
    """Muestra el encabezado del sistema con datos de configuración."""
    print("\n" + "=" * 50)
    print(f"  {config['app_name']}  v{config['app_version']}")
    print(f"  Administrador: {config['admin_user']}")
    print("=" * 50)


def mostrar_menu() -> None:
    """Imprime las opciones del menú principal."""
    print("\n  MENÚ PRINCIPAL")
    print("  1. Registrar usuario")
    print("  2. Listar usuarios")
    print("  3. Buscar usuario")
    print("  4. Salir")
    print("-" * 50)


def flujo_registrar() -> None:
    """Solicita los datos e intenta registrar un nuevo usuario."""
    print("\n-- REGISTRAR NUEVO USUARIO --")
    try:
        nombre = input("  Nombre completo : ")
        edad   = input("  Edad            : ")
        correo = input("  Correo          : ")

        usuario = registrar_usuario(nombre, edad, correo)
        print(f"\n  ✔ Usuario registrado exitosamente:")
        print(f"    ID     : {usuario['id']}")
        print(f"    Nombre : {usuario['nombre']}")
        print(f"    Edad   : {usuario['edad']} años")
        print(f"    Correo : {usuario['correo']}")

    except ErrorValidacion as e:
        print(f"\n  ✘ Error de validación: {e}")
    except ValueError as e:
        print(f"\n  ✘ Error: {e}")


def flujo_listar() -> None:
    """Muestra todos los usuarios registrados en el sistema."""
    print("\n-- LISTA DE USUARIOS --")
    usuarios = listar_usuarios()

    if not usuarios:
        print("  (No hay usuarios registrados aún)")
        return

    print(f"  Total: {len(usuarios)} usuario(s)\n")
    print(f"  {'ID':<5} {'Nombre':<25} {'Edad':<6} {'Correo'}")
    print("  " + "-" * 60)
    for u in usuarios:
        print(f"  {u['id']:<5} {u['nombre']:<25} {u['edad']:<6} {u['correo']}")


def flujo_buscar() -> None:
    """Solicita un término y muestra los usuarios que coincidan."""
    print("\n-- BUSCAR USUARIO --")
    termino = input("  Ingrese nombre o correo a buscar: ").strip()

    if not termino:
        print("  ✘ Debe ingresar un término de búsqueda.")
        return

    resultados = buscar_usuario(termino)

    if not resultados:
        print(f"  No se encontraron usuarios con '{termino}'.")
        return

    print(f"\n  Se encontró(aron) {len(resultados)} resultado(s):\n")
    print(f"  {'ID':<5} {'Nombre':<25} {'Edad':<6} {'Correo'}")
    print("  " + "-" * 60)
    for u in resultados:
        print(f"  {u['id']:<5} {u['nombre']:<25} {u['edad']:<6} {u['correo']}")


def main() -> None:
    """Función principal: carga configuración y ejecuta el ciclo del menú."""
    config = obtener_configuracion()
    mostrar_encabezado(config)

    opciones = {
        "1": flujo_registrar,
        "2": flujo_listar,
        "3": flujo_buscar,
    }

    while True:
        mostrar_menu()
        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "4":
            print("\n  ¡Hasta luego! Cerrando el sistema...\n")
            break
        elif opcion in opciones:
            opciones[opcion]()
        else:
            print("  ✘ Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
