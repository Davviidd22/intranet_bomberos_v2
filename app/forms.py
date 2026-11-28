from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, SelectField, DateField, IntegerField, TextAreaField
from wtforms.validators import DataRequired, Optional, Email, EqualTo, Length

JERARQUIAS_BOMBERILES = [
    ("", "Seleccione una jerarquía..."),
    ("Distinguido", "Distinguido"),
    ("Cabo Segundo", "Cabo Segundo"),
    ("Cabo Primero", "Cabo Primero"),
    ("Sargento Segundo", "Sargento Segundo"),
    ("Sargento Primero", "Sargento Primero"),
    ("Sargento Ayudante", "Sargento Ayudante"),
    ("Subteniente", "Subteniente"),
    ("Teniente", "Teniente"),
    ("Capitán", "Capitán"),
    ("Mayor", "Mayor"),
    ("Teniente Coronel", "Teniente Coronel"),
    ("Coronel", "Coronel"),
    ("General de Brigada", "General de Brigada")
]

class LoginForm(FlaskForm):
    email = StringField("Correo electrónico", validators=[DataRequired(), Email(message="Ingresa un correo válido")])
    password = PasswordField("Contraseña", validators=[DataRequired()])
    submit = SubmitField("Iniciar sesión")


class RegistroForm(FlaskForm):
    cedula = StringField("Cédula de identidad", validators=[DataRequired(), Length(max=20)])
    apellido_y_nombre = StringField("Apellido y nombre", validators=[DataRequired(), Length(max=150)])
    email = StringField("Correo electrónico", validators=[DataRequired(), Email(message="Correo inválido"), Length(max=120)])
    password = PasswordField("Contraseña", validators=[DataRequired(), Length(min=8, message="Mínimo 8 caracteres")])
    password_confirmar = PasswordField(
        "Confirmar contraseña",
        validators=[DataRequired(), EqualTo("password", message="Las contraseñas no coinciden")],
    )
    codigo_institucional = StringField("Código de acceso institucional", validators=[DataRequired()])
    submit = SubmitField("Crear mi cuenta")

class CambiarPasswordForm(FlaskForm):
    password_actual = PasswordField("Contraseña Actual", validators=[DataRequired()])
    password_nueva = PasswordField("Nueva Contraseña", validators=[DataRequired(), Length(min=6)])
    password_confirmar = PasswordField("Confirmar Nueva Contraseña", validators=[DataRequired(), EqualTo("password_nueva")])
    submit = SubmitField("Actualizar Contraseña")

class PersonalForm(FlaskForm):
    apellido_y_nombre = StringField("Apellidos y Nombres", validators=[DataRequired()])
    sexo = SelectField("Sexo", choices=[("", "Seleccionar..."), ("M", "Masculino"), ("F", "Femenino")], validators=[Optional()])
    fecha_nacimiento = DateField("Fecha de Nacimiento", validators=[Optional()])
    tipo_sangre = StringField("Tipo de Sangre", validators=[Optional()])
    no_de_hijos = IntegerField("Número de Hijos", validators=[Optional()])
    telefono = StringField("Teléfono", validators=[Optional()])
    correo_electronico = StringField("Correo Electrónico", validators=[Optional(), Email()])
    direccion = TextAreaField("Dirección de Habitación", validators=[Optional()])
    
    estatura = StringField("Estatura (m)", validators=[Optional()])
    peso = StringField("Peso (kg)", validators=[Optional()])
    talla_pantalon = StringField("Talla Pantalón", validators=[Optional()])
    talla_camisa = StringField("Talla Camisa", validators=[Optional()])
    talla_calzado = StringField("Talla Calzado", validators=[Optional()])
    talla_franela = StringField("Talla Franela", validators=[Optional()])
    
    expediente_pdf = FileField("Cargar Expediente (PDF)", validators=[Optional(), FileAllowed(["pdf"], "Solo archivos PDF")])
    submit = SubmitField("Guardar Cambios")

class AscensoForm(FlaskForm):
    jerarquia_nueva = SelectField("Nueva Jerarquía", choices=JERARQUIAS_BOMBERILES, validators=[DataRequired()])
    fecha_ascenso = DateField("Fecha de Ascenso", validators=[DataRequired()])
    num_resolucion = StringField("N° de Orden / Resolución", validators=[Optional()])
    observaciones = TextAreaField("Observaciones", validators=[Optional()])
    submit = SubmitField("Registrar Ascenso")

class NominaForm(FlaskForm):
    numero_cuenta = StringField("Número de Cuenta Bancaria", validators=[Optional()])
    nomina_de_adscripcion = StringField("Nómina de Adscripción", validators=[Optional()])
    cargo_nomina = StringField("Cargo en Nómina", validators=[Optional()])
    observaciones = TextAreaField("Observaciones", validators=[Optional()])
    submit = SubmitField("Guardar Datos de Nómina")

class EgresoForm(FlaskForm):
    fecha_egreso = DateField("Fecha de Egreso", validators=[DataRequired()])
    tipo_egreso = SelectField("Tipo de Egreso", choices=[("", "Seleccionar..."), ("Renuncia", "Renuncia"), ("Jubilacion", "Jubilación"), ("Baja", "Baja"), ("Destitucion", "Destitución")], validators=[DataRequired()])
    motivo_egreso = TextAreaField("Motivo del Egreso", validators=[Optional()])
    observaciones = TextAreaField("Observaciones", validators=[Optional()])
    submit = SubmitField("Registrar Egreso")