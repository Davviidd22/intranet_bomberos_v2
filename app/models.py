from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager


class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    cedula = db.Column(db.String(20), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="empleado")
    activo = db.Column(db.Boolean, default=True, nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

    personal = db.relationship("Personal", backref="usuario", uselist=False, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def es_admin(self):
        return self.rol == "admin"


@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))


class Personal(db.Model):
    __tablename__ = "personal"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), unique=True, nullable=True)
    cedula_identidad = db.Column(db.String(20), unique=True, nullable=False)
    apellido_y_nombre = db.Column(db.String(150), nullable=False)
    sexo = db.Column(db.String(10))
    fecha_nacimiento = db.Column(db.Date)
    tipo_sangre = db.Column(db.String(5))
    no_de_hijos = db.Column(db.Integer, default=0)
    telefono = db.Column(db.String(30))
    correo_electronico = db.Column(db.String(120))
    direccion = db.Column(db.Text)
    
    jerarquia = db.Column(db.String(100))
    fecha_de_orden = db.Column(db.Date)
    n_de_orden = db.Column(db.String(50))
    destacamentos = db.Column(db.String(100))
    fecha_ingreso_bomberos = db.Column(db.Date)
    anos_de_servicio = db.Column(db.Integer)
    nivel_academico_unes = db.Column(db.String(100))
    
    estatura = db.Column(db.String(10))
    peso = db.Column(db.String(10))
    talla_pantalon = db.Column(db.String(10))
    talla_camisa = db.Column(db.String(10))
    talla_calzado = db.Column(db.String(10))
    talla_franela = db.Column(db.String(10))
    
    expediente_pdf = db.Column(db.String(255))
    activo = db.Column(db.Boolean, default=True)

    ascensos = db.relationship("Ascenso", backref="personal", lazy="dynamic", cascade="all, delete-orphan", order_by="Ascenso.fecha_ascenso.desc()")
    nomina = db.relationship("Nomina", backref="personal", uselist=False, cascade="all, delete-orphan")
    egreso = db.relationship("Egreso", backref="personal", uselist=False, cascade="all, delete-orphan")


class Ascenso(db.Model):
    __tablename__ = "ascensos"

    id = db.Column(db.Integer, primary_key=True)
    personal_id = db.Column(db.Integer, db.ForeignKey("personal.id"), nullable=False)
    jerarquia_anterior = db.Column(db.String(100), nullable=False)
    jerarquia_nueva = db.Column(db.String(100), nullable=False)
    fecha_ascenso = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    num_resolucion = db.Column(db.String(100))
    observaciones = db.Column(db.Text)


class Nomina(db.Model):
    __tablename__ = "nomina"

    id = db.Column(db.Integer, primary_key=True)
    personal_id = db.Column(db.Integer, db.ForeignKey("personal.id"), unique=True, nullable=False)
    numero_cuenta = db.Column(db.String(30))
    nomina_de_adscripcion = db.Column(db.String(100))
    cargo_nomina = db.Column(db.String(100))
    observaciones = db.Column(db.Text)


class Egreso(db.Model):
    __tablename__ = "egresos"

    id = db.Column(db.Integer, primary_key=True)
    personal_id = db.Column(db.Integer, db.ForeignKey("personal.id"), unique=True, nullable=False)
    fecha_egreso = db.Column(db.Date, nullable=False)
    tipo_egreso = db.Column(db.String(50), nullable=False)
    motivo_egreso = db.Column(db.Text)
    observaciones = db.Column(db.Text)
    registrado_por = db.Column(db.String(20))