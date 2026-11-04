from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import Usuario
from app.forms import LoginForm, CambiarPasswordForm

auth_bp = Blueprint("auth", __name__)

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
        usuario = Usuario.query.filter_by(cedula=form.cedula.data.strip()).first()

        if usuario is None or not usuario.check_password(form.password.data):
            flash("Cédula o contraseña incorrectos.", "danger")
            return redirect(url_for("auth.login"))

        if not usuario.activo:
            flash("Esta cuenta está inactiva. Contacta a RRHH.", "danger")
            return redirect(url_for("auth.login"))

        login_user(usuario)
        return redirect(url_for("personal.mi_perfil"))

    return render_template("login.html", form=form)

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