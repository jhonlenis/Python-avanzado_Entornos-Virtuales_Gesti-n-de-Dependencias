# 🧑‍💻 Sistema Modular de Configuración y Gestión de Usuarios

Proyecto integrador desarrollado en Python que permite gestionar usuarios desde consola,
aplicando buenas prácticas de modularización, entornos virtuales, gestión de dependencias
y variables de entorno.

---

## 📁 Estructura del Proyecto

```
sistema_usuarios/
├── app/
│   ├── __init__.py
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py
│   │   └── validaciones.py
│   └── config/
│       ├── __init__.py
│       └── settings.py
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuración del Entorno Virtual

### Opción 1 – Con `venv` (incluido en Python)

```bash
# Crear entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Linux / macOS
source venv/bin/activate
```

### Opción 2 – Con `virtualenv`

```bash
pip install virtualenv
virtualenv venv
venv\Scripts\activate
```

### Opción 3 – Con `uv`

```bash
pip install uv
uv venv
.venv\Scripts\activate
```

---

## 📦 Instalación de Dependencias

```bash
pip install -r requirements.txt
```

Con `uv`:

```bash
uv pip install -r requirements.txt
```

Para generar el archivo `requirements.txt`:

```bash
pip freeze > requirements.txt
```

---

## 🔑 Variables de Entorno

Copia el archivo de ejemplo y edítalo:

```bash
cp .env.example .env
```

Contenido del `.env`:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

El módulo `settings.py` las carga con `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()
app_name = os.getenv("APP_NAME")
```

> ⚠️ Nunca subas el archivo `.env` a GitHub. El `.gitignore` ya lo excluye.

---

## ▶️ Ejecución del Sistema

Desde la carpeta raíz del proyecto (donde está `main.py`):

```bash
python main.py
```

---

## 📸 Capturas de Pantalla

### 1. Creación del Entorno Virtual

Comando ejecutado para crear el entorno virtual con `venv`:

![Comando venv](images/Comando_venv_venv.png)

Carpeta `venv/` generada dentro del proyecto:

![Carpeta venv creada](images/Creacion_carpeta_venv.png)

---

### 2. Instalación de Dependencias

Instalación de `python-dotenv` desde el archivo `requirements.txt`:

![Instalación de dependencias](images/archivo_requirements.png)

---

### 3. Ejecución del Sistema

Registro de un nuevo usuario en el sistema:

![Registro de usuario](images/Ejecucion/Registro_usuario.png)

Listado de todos los usuarios registrados:

![Lista de usuarios](images/Ejecucion/lista_usuarios.png)

Búsqueda de un usuario por nombre o correo:

![Búsqueda de usuario](images/Ejecucion/buscar_usuario.png)

Salida del sistema:

![Salir del sistema](images/Ejecucion/salir_sistema.png)

---

### 4. Uso de Variables de Entorno

Archivo `.env` con las variables configuradas y el encabezado del sistema
mostrando que fueron leídas correctamente:

![Variables de entorno](images/Archivo_env.png)

---

## 🧩 Explicación de la Estructura Modular del Proyecto

El proyecto está organizado como un **paquete Python** llamado `app`, que contiene
dos subpaquetes con responsabilidades bien definidas:

### `app/config/settings.py`
Carga las variables de entorno definidas en el archivo `.env` usando `python-dotenv`.
Expone la función `obtener_configuracion()` que retorna un diccionario con los valores
de `APP_NAME`, `APP_VERSION` y `ADMIN_USER`.

### `app/usuarios/validaciones.py`
Contiene las funciones de validación de datos de entrada:
- `validar_nombre()` → verifica que no esté vacío y solo tenga letras.
- `validar_edad()` → verifica que sea un número entero en rango válido.
- `validar_correo()` → verifica el formato básico del correo.
- `ErrorValidacion` → excepción personalizada para errores de validación.

### `app/usuarios/gestor.py`
Módulo principal de gestión de usuarios:
- `registrar_usuario()` → valida y agrega un usuario a la lista en memoria.
- `listar_usuarios()` → retorna todos los usuarios registrados.
- `buscar_usuario()` → filtra usuarios por nombre o correo.

### `main.py`
Punto de entrada del programa. Presenta el menú interactivo en consola,
llama a los módulos del paquete `app` y maneja las excepciones con mensajes claros al usuario.

### Archivos `__init__.py`
Cada carpeta del paquete contiene un `__init__.py` que define qué funciones
y clases son accesibles desde afuera, siguiendo el principio de encapsulamiento.

---

## 🎥 Reflexión Final en Video

> 📽️ **Link del video en YouTube:**
>
> 🔗 _(Pendiente — se actualizará una vez grabado el video)_

En el video se reflexiona sobre:

- **Ventajas de modularizar:** dividir el código en módulos hace que cada archivo
  tenga una sola responsabilidad, facilitando el mantenimiento, la lectura del código
  y el trabajo en equipo sin conflictos.

- **Importancia de aislar dependencias:** los entornos virtuales evitan que las
  librerías de un proyecto interfieran con otros proyectos en el mismo computador,
  y permiten reproducir el entorno exacto en cualquier máquina usando `requirements.txt`.

- **Uso seguro de variables de entorno:** guardar datos sensibles como contraseñas
  o tokens en el archivo `.env` (excluido del repositorio) evita exponer información
  privada en GitHub y hace que la aplicación sea más segura y flexible para diferentes
  entornos (desarrollo, producción).

---
