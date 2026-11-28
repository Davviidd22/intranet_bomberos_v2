from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from app import db
from app.models import Usuario, Personal
from app.forms import LoginForm, CambiarPasswordForm, RegistroForm

auth_bp = Blueprint("auth", __name__)

CODIGO_INSTITUCIONAL = "BOMBEROS2026"


@auth_bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("personal.mi_perfil"))
    return redirect(url_for("auth.login"))


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("personal.mi_perfil"))

    form = LoginForm()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form.email.data.strip().lower()).first()

        if usuario is None or not usuario.check_password(form.password.data):
            flash("Correo electrónico o contraseña incorrectos.", "danger")
            return redirect(url_for("auth.login"))

        if not usuario.activo:
            flash("Esta cuenta está inactiva. Contacta a RRHH.", "danger")
            return redirect(url_for("auth.login"))

        login_user(usuario)
        return redirect(url_for("personal.mi_perfil"))

    return render_template("login.html", form=form)


@auth_bp.route("/registro", methods=["GET", "POST"])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for("personal.mi_perfil"))

    form = RegistroForm()
    if form.validate_on_submit():
        if form.codigo_institucional.data.strip() != CODIGO_INSTITUCIONAL:
            flash("El código de acceso institucional es incorrecto.", "danger")
            return redirect(url_for("auth.registro"))

        email = form.email.data.strip().lower()
        cedula = form.cedula.data.strip()

        if Usuario.query.filter_by(email=email).first():
            flash("Ese correo electrónico ya está registrado.", "danger")
            return redirect(url_for("auth.registro"))

        if Usuario.query.filter_by(cedula=cedula).first() or Personal.query.filter_by(cedula_identidad=cedula).first():
            flash("Ya existe un registro con esa cédula de identidad.", "danger")
            return redirect(url_for("auth.registro"))

        nuevo_usuario = Usuario(
            email=email,
            cedula=cedula,
            rol="empleado",
            activo=True
        )
        nuevo_usuario.set_password(form.password.data)
        db.session.add(nuevo_usuario)
        db.session.flush()

        nueva_ficha = Personal(
            usuario_id=nuevo_usuario.id,
            cedula_identidad=cedula,
            apellido_y_nombre=form.apellido_y_nombre.data.strip(),
            correo_electronico=email,
            activo=True
        )
        db.session.add(nueva_ficha)
        db.session.commit()

        login_user(nuevo_usuario)
        flash("¡Cuenta creada exitosamente! Completa tus datos personales en tu ficha.", "success")
        return redirect(url_for("personal.mi_perfil"))

    return render_template("registro.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/cambiar-password", methods=["GET", "POST"])
@login_required
def cambiar_password():
    form = CambiarPasswordForm()
    if form.validate_on_submit():
        if not current_user.check_password(form.password_actual.data):
            flash("La contraseña actual no es correcta.", "danger")
            return redirect(url_for("auth.cambiar_password"))

        current_user.set_password(form.password_nueva.data)
        db.session.commit()
        flash("Contraseña actualizada correctamente.", "success")
        return redirect(url_for("personal.mi_perfil"))

    return render_template("cambiar_password.html", form=form)