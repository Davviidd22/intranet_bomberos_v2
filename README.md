# Intranet — Institución Bomberil

Proyecto base en **Flask + MySQL** con autenticación y seguridad implementadas
manualmente en Python (sin depender del sistema de auth de un framework como
Django), para el trabajo especial de grado (TSU).

## Estructura del proyecto

```
intranet_bomberos/
├── app/
│   ├── __init__.py        # Fábrica de la app, extensiones (db, login, csrf)
│   ├── models.py          # Usuario, Personal, Nomina, Egreso
│   ├── forms.py           # Formularios con validación (WTForms)
│   ├── decorators.py      # @requiere_rol para controlar acceso por rol
│   ├── utils.py           # Guardado seguro del PDF del expediente
│   ├── routes/
│   │   ├── auth.py        # login, logout, cambiar contraseña
│   │   ├── personal.py    # autoservicio del empleado + listado RRHH
│   │   ├── nomina.py      # gestión de nómina (solo admin)
│   │   └── egresos.py     # registro de egresos (solo admin)
│   └── templates/         # vistas HTML (Bootstrap 5)
├── config.py               # configuración leída desde variables de entorno
├── run.py                  # punto de entrada
├── create_admin.py         # crea las tablas + primer usuario admin
├── schema.sql               # creación de la base de datos MySQL
├── requirements.txt
└── .env.example
```

## Módulos y cómo se relacionan

- **Personal**: ficha base con todos los campos de
  `DATA_GENERAL_TALENTO_HUMANO.xlsx` (identificación, destacamento,
  jerarquía, servicio, académico, tallas, contacto, expediente PDF).
- **Nomina** (movimiento de personal) y **Egreso**: extienden el registro de
  Personal (relación 1 a 1 por `personal_id`). Nomina NO maneja sueldo ni
  pagos — la institución no paga la nómina, solo registra a qué nómina de
  adscripción y cargo pertenece cada persona.
- **Usuario**: cuenta de acceso ligada a Personal, con rol `admin` o
  `empleado`. El rol decide qué puede ver/editar cada quien.

## Seguridad implementada

- Contraseñas con hash (`pbkdf2:sha256` vía `werkzeug.security`), nunca en
  texto plano.
- Sesiones gestionadas por `Flask-Login`.
- Control de acceso por rol con el decorador propio `@requiere_rol("admin")`.
- Protección CSRF en todos los formularios (`Flask-WTF`).
- Consultas a la base de datos siempre vía el ORM (SQLAlchemy), lo que evita
  la inyección SQL por diseño.
- Subida de PDF: se valida la extensión y se genera un nombre de archivo
  nuevo (no el original) para evitar path traversal.
- Credenciales de MySQL y `SECRET_KEY` fuera del código, en `.env`.

## Instalación

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# editar .env con tus credenciales reales de MySQL

mysql -u root -p < schema.sql   # crea la base de datos y el usuario MySQL

python create_admin.py          # crea las tablas y el primer admin

python run.py                   # levanta el servidor de desarrollo
```

Luego entra a `http://localhost:5000/login` con la cédula y contraseña del
administrador que creaste.

## Pendiente por definir contigo

- Catálogo cerrado de valores para `tipo_egreso` (renuncia, jubilación,
  destitución, fallecimiento, etc.) si tu institución maneja una lista fija.
- Si el administrador (RRHH) también debe poder editar la ficha de
  Personal directamente, o solo el propio empleado vía autoservicio.
