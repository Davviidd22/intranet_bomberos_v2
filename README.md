# Intranet — Institución Bomberil (Bomberos Aeronáuticos)

Sistema web de gestión administrativa y de Talento Humano desarrollado en **Flask + MySQL/MariaDB**, con autenticación, control de acceso por roles y seguridad implementada en Python para el Trabajo Especial de Grado (TSU).

Diseñado para operar en red local (**LAN**) mediante el servidor WSGI **Waitress**, con identidad visual institucional personalizada.

---

## Estructura del proyecto

```text
intranet_bomberos_v2/
├── app/
│   ├── __init__.py            # Fábrica de la aplicación y extensiones (db, login, csrf)
│   ├── models.py              # Modelos ORM: Usuario, Personal, Ascenso, Nomina, Egreso
│   ├── forms.py               # Formularios y validaciones con WTForms
│   ├── decorators.py          # Decorador @requiere_rol para control de acceso por rol
│   ├── utils.py               # Utilidades y guardado seguro de expedientes PDF
│   ├── routes/
│   │   ├── auth.py            # Inicio de sesión, registro institucional, logout y cambio de clave
│   │   ├── personal.py        # Autoservicio de perfil y gestión de personal (RRHH)
│   │   ├── ascensos.py        # Historial y registro de promociones/ascensos
│   │   ├── nomina.py          # Gestión de movimientos y adscripción de nómina (admin)
│   │   └── egresos.py         # Registro de egresos y bajas de personal (admin)
│   └── static/
│       ├── css/
│       │   └── intranet.css   # Hoja de estilos institucional (tema azul)
│       ├── img/
│       │   └── logo_bomberos.jpg # Escudo institucional
│       └── uploads/           # Almacenamiento de expedientes digitales en PDF
├── templates/                 # Vistas HTML con Jinja2 y Bootstrap 5
├── config.py                  # Configuración del entorno y conexión a MySQL
├── run.py                     # Punto de entrada de la aplicación
├── create_admin.py            # Inicialización de tablas y creación del primer administrador
├── iniciar_intranet.bat       # Script de ejecución en producción local (Waitress LAN)
├── schema.sql                 # Script SQL de estructura de la base de datos
├── requirements.txt           # Dependencias del proyecto
└── .env                       # Variables de entorno (credenciales y claves)
```

---

## Módulos y funcionalidades

- **Autenticación y Registro Institucional (`auth`)**:
  - Inicio de sesión mediante **correo electrónico** y contraseña.
  - Autoregistro de funcionarios validado mediante **código institucional** suministrado por Recursos Humanos.
  - Cambio de contraseña para usuarios autenticados.
- **Gestión de Personal (`personal`)**:
  - Ficha integral del funcionario (datos personales, jerarquía, destacamento, años de servicio, nivel académico UNES, dotación/tallas, contacto y expediente digital en PDF).
  - Vista de autoservicio (**Mi perfil**) para actualización de datos y carga de expediente PDF.
  - Panel administrativo (**Personal RRHH**) para consulta de personal activo y visualización de expedientes.
- **Historial de Ascensos y Promociones (`ascensos`)**:
  - Registro cronológico de ascensos de jerarquía (jerarquía anterior, nueva jerarquía, fecha, número de resolución u orden del día y observaciones), asociado 1 a muchos con cada funcionario.
- **Movimientos de Nómina (`nomina`)**:
  - Registro de nómina de adscripción, cargo y datos bancarios asociados al funcionario (sin gestión de pagos directos).
- **Egresos (`egresos`)**:
  - Registro formal de bajas/egresos de personal con fecha, tipo y motivo.

---

## Seguridad implementada

- **Contraseñas cifradas**: Almacenamiento mediante hash (`pbkdf2:sha256` con `werkzeug.security`).
- **Gestión de sesiones**: Control de sesiones activas mediante `Flask-Login`.
- **Control de acceso basado en roles (RBAC)**: Diferenciación entre rol `admin` (RRHH) y `empleado` mediante el decorador `@requiere_rol("admin")`.
- **Protección CSRF**: Tokens de verificación en todos los formularios (`Flask-WTF`).
- **Prevención de inyección SQL**: Consultas parametrizadas gestionadas íntegramente mediante el ORM `SQLAlchemy`.
- **Gestión segura de archivos**: Validación de archivos PDF y almacenamiento controlado en `app/static/uploads/`.
- **Aislamiento de credenciales**: Configuración sensible (`SECRET_KEY`, credenciales de MySQL y código institucional) gestionada fuera del código fuente mediante `.env`.

---

## Instalación y puesta en marcha

### 1. Preparar entorno y dependencias
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configurar variables de entorno y base de datos
1. Copia `.env.example` a `.env` y configura las credenciales de MySQL/MariaDB, la `SECRET_KEY` y el código de registro institucional.
2. Crea la base de datos en MySQL (desde consola o phpMyAdmin):
   ```bash
   mysql -u root -p < schema.sql
   ```
3. Inicializa las tablas y crea el usuario administrador:
   ```bash
   python create_admin.py
   ```

### 3. Ejecución en red local (LAN)
- **Modo producción local (recomendado):** Ejecuta `iniciar_intranet.bat` para levantar el servidor WSGI **Waitress** escuchando en `0.0.0.0:5000`.
- **Modo desarrollo:** Ejecuta `python run.py`.

### 4. Acceso desde equipos en la red
- **En el servidor local:** `http://127.0.0.1:5000/login`
- **Desde otros equipos o dispositivos móviles en la misma LAN:** `http://<IP_DEL_SERVIDOR>:5000/login` (asegurando que el puerto TCP `5000` esté permitido en el Firewall de Windows en red privada).