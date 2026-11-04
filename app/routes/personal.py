from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Personal
from app.forms import PersonalForm
from app.decorators import requiere_rol
from app.utils import guardar_expediente_pdf

personal_bp = Blueprint("personal", __name__)

@personal_bp.route("/perfil", methods=["GET", "POST"])
@login_required
def mi_perfil():
    ficha = current_user.personal
    if ficha is None:
        flash("Tu cuenta no tiene una ficha de personal asociada. Contacta a RRHH.", "warning")
        return redirect(url_for("auth.login"))

    form = PersonalForm(obj=ficha)

    if form.validate_on_submit():
        form.populate_obj(ficha)

        if form.expediente_pdf.data:
            try:
                nombre_archivo = guardar_expediente_pdf(form.expediente_pdf.data, ficha.cedula_identidad)
                ficha.expediente_pdf = nombre_archivo
            except ValueError as error:
                flash(str(error), "danger")
                return redirect(url_for("personal.mi_perfil"))

        db.session.commit()
        flash("Tus datos fueron actualizados correctamente.", "success")
        return redirect(url_for("personal.mi_perfil"))

    return render_template("perfil.html", form=form, ficha=ficha)

@personal_bp.route("/rrhh/personal")
@login_required
@requiere_rol("admin")
def listado_personal():
    personas = Personal.query.filter_by(activo=True).order_by(Personal.apellido_y_nombre).all()
    return render_template("listado_personal.html", personas=personas)

@personal_bp.route("/rrhh/personal/<int:personal_id>")
@login_required
@requiere_rol("admin")
def detalle_personal(personal_id):
    ficha = Personal.query.get_or_404(personal_id)
    return render_template("detalle_personal.html", ficha=ficha)