from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Personal, Egreso
from app.forms import EgresoForm
from app.decorators import requiere_rol

egresos_bp = Blueprint("egresos", __name__)

@egresos_bp.route("/rrhh/egresos/<int:personal_id>", methods=["GET", "POST"])
@login_required
@requiere_rol("admin")
def registrar_egreso(personal_id):
    ficha = Personal.query.get_or_404(personal_id)
    registro_egreso = ficha.egreso or Egreso(personal_id=ficha.id)

    form = EgresoForm(obj=registro_egreso)

    if form.validate_on_submit():
        form.populate_obj(registro_egreso)
        registro_egreso.registrado_por = current_user.cedula

        if registro_egreso.id is None:
            db.session.add(registro_egreso)

        ficha.activo = False
        if ficha.usuario:
            ficha.usuario.activo = False

        db.session.commit()
        flash("Egreso registrado. El personal fue marcado como inactivo.", "success")
        return redirect(url_for("personal.listado_personal"))

    return render_template("egreso.html", form=form, ficha=ficha)