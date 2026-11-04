from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from app import db
from app.models import Personal, Nomina
from app.forms import NominaForm
from app.decorators import requiere_rol

nomina_bp = Blueprint("nomina", __name__)

@nomina_bp.route("/rrhh/nomina/<int:personal_id>", methods=["GET", "POST"])
@login_required
@requiere_rol("admin")
def gestionar_nomina(personal_id):
    ficha = Personal.query.get_or_404(personal_id)
    registro_nomina = ficha.nomina or Nomina(personal_id=ficha.id)

    form = NominaForm(obj=registro_nomina)

    if form.validate_on_submit():
        form.populate_obj(registro_nomina)
        if registro_nomina.id is None:
            db.session.add(registro_nomina)
        db.session.commit()
        flash("Datos de nómina guardados correctamente.", "success")
        return redirect(url_for("nomina.gestionar_nomina", personal_id=ficha.id))

    return render_template("nomina.html", form=form, ficha=ficha)