# 📦 Inventario MVC — Flask + MySQL

Aplicación web construida con **Python (Flask)** siguiendo el patrón **MVC** y agregando capas de **Repository** y **Service**. Incluye un **CRUD** completo de la tabla `productos` con interfaz moderna.

---

## 🏗️ Estructura del proyecto

```
mvc03/
├── app/
│   ├── __init__.py                  # Factory de la app Flask
│   ├── config.py                    # Configuración (lee .env)
│   ├── controllers/                 # 🟦 Capa Controller (rutas)
│   │   └── producto_controller.py
│   ├── models/                      # 🟩 Capa Model (entidades)
│   │   └── producto.py
│   ├── repositories/                # 🟪 Capa Repository (SQL)
│   │   └── producto_repository.py
│   ├── services/                    # 🟧 Capa Service (lógica de negocio)
│   │   └── producto_service.py
│   ├── templates/                   # Vistas (Jinja2)
│   │   ├── base.html
│   │   └── productos/
│   │       ├── index.html
│   │       ├── form.html
│   │       └── ver.html
│   └── static/css/style.css         # Estilos modernos
├── database/
│   └── schema.sql                   # Script de creación de BD
├── venv/                            # Entorno virtual
├── .env.example                     # Variables de entorno (ejemplo)
├── .gitignore
├── requirements.txt
├── run.py                           # Punto de entrada
└── README.md
```

### Flujo de capas

```
HTTP Request
   ↓
Controller  (recibe request, valida formato)
   ↓
Service     (lógica de negocio + validaciones)
   ↓
Repository  (acceso a MySQL)
   ↓
Model       (entidad Producto)
```

---

## ✅ Requisitos previos

- **Python 3.10 o superior** ([descargar](https://www.python.org/downloads/))
- **MySQL 8.x** en ejecución ([descargar](https://dev.mysql.com/downloads/mysql/))
- **Git** (opcional)

> En Windows, `mysqlclient` requiere las **Build Tools de Visual C++**. Si la instalación falla, instala desde: <https://visualstudio.microsoft.com/visual-cpp-build-tools/> o usa el wheel precompilado (ya incluido en `requirements.txt`).

---

## 🚀 Instalación paso a paso

### 1. Clonar / descargar el proyecto

```bash
cd c:\Users\brand\workspace\universidad\2026_1\ICC\Semana_6\mvc03
```

### 2. Crear el entorno virtual

```powershell
# Windows (PowerShell)
python -m venv venv
```

```bash
# Linux / macOS
python3 -m venv venv
```

### 3. Activar el entorno virtual

```powershell
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
```

```cmd
:: Windows (CMD)
venv\Scripts\activate.bat
```

```bash
# Linux / macOS
source venv/bin/activate
```

> Si PowerShell bloquea la activación, ejecuta **una sola vez**:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

### 4. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Crear la base de datos en MySQL

Conéctate a tu servidor MySQL y ejecuta el script:

```bash
mysql -u root -p < database/schema.sql
```

O bien, ábrelo en **MySQL Workbench / DBeaver** y ejecútalo. Esto crea:

- La base de datos `mvc03_db`
- La tabla `productos` con columnas: `id`, `nombre`, `descripcion`, `precio`, `stock`
- 5 registros de ejemplo

### 6. Configurar variables de entorno

Copia el archivo de ejemplo y edítalo con tus credenciales:

```powershell
# Windows
copy .env.example .env
```

```bash
# Linux / macOS
cp .env.example .env
```

Edita `.env` con tu configuración:

```ini
SECRET_KEY=cambia_esta_clave

MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=tu_password_aqui
MYSQL_DB=mvc03_db
```

---

## ▶️ Ejecutar la aplicación

Con el entorno virtual activado:

```bash
python run.py
```

Verás algo así:

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Abre tu navegador en **http://localhost:5000** 🎉

---

## 🧭 Funcionalidades del CRUD

| Acción      | Método | Ruta                            |
|-------------|--------|---------------------------------|
| Listar      | GET    | `/productos/`                   |
| Crear       | GET/POST | `/productos/nuevo`            |
| Ver detalle | GET    | `/productos/<id>`               |
| Editar      | GET/POST | `/productos/<id>/editar`      |
| Eliminar    | POST   | `/productos/<id>/eliminar`      |

---

## 🎨 Características de la UI

- ✨ Diseño **moderno y minimalista** con tipografía **Inter**
- 🎨 Paleta basada en gradientes índigo/violeta
- 📊 **Dashboard de estadísticas** (total productos, valor inventario, stock)
- 🏷️ **Badges de stock** con indicadores de color (verde / amarillo / rojo)
- 📱 **Responsive** (desktop, tablet, móvil)
- ⚡ **Mensajes flash** animados para feedback de acciones
- 🔍 Confirmación antes de eliminar productos
- 🚫 Estado vacío amigable cuando no hay productos

---

## 🛠️ Solución de problemas

### `ModuleNotFoundError: No module named 'flask'`
- Verifica que activaste el entorno virtual antes de ejecutar.

### `OperationalError: Can't connect to MySQL server`
- Comprueba que MySQL esté corriendo y que las credenciales en `.env` sean correctas.

### `mysqlclient` falla al instalar en Windows
- Instala **Microsoft C++ Build Tools** o usa: `pip install mysqlclient --only-binary :all:`

### Puerto 5000 ocupado
- Cambia el puerto en `run.py`: `app.run(port=5001)`

---

## 📚 Stack utilizado

- **Flask 3.0** — micro-framework web
- **Flask-MySQLdb** — conector a MySQL
- **mysqlclient** — driver MySQL para Python
- **python-dotenv** — variables de entorno
- **Jinja2** — motor de plantillas
- **HTML5 + CSS3** — interfaz (sin frameworks JS)

---

## 📄 Licencia

Proyecto educativo — Curso ICC Semana 6 · Universidad UTEC
