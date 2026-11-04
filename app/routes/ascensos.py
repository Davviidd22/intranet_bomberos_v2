from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from app import db
from app.models import Personal, Ascenso
from app.forms import AscensoForm
from app.decorators import requiere_rol

ascensos_bp = Blueprint("ascensos", __name__, url_prefix="/ascensos")

@ascensos_bp.route("/registrar/<int:personal_id>", methods=["GET", "POST"])
@login_required
@requiere_rol("admin")
def registrar_ascenso(personal_id):
    funcionario = Personal.query.get_or_404(personal_id)
    form = AscensoForm()

    if form.validate_on_submit():
        nuevo_ascenso = Ascenso(
            personal_id=funcionario.id,
            jerarquia_anterior=funcionario.jerarquia or "Sin jerarquía asignada",
            jerarquia_nueva=form.jerarquia_nueva.data,
            fecha_ascenso=form.fecha_ascenso.data,
            num_resolucion=form.num_resolucion.data,
            observaciones=form.observaciones.data
        )

        funcionario.jerarquia = form.jerarquia_nueva.data
        funcionario.fecha_de_orden = form.fecha_ascenso.data
        if form.num_resolucion.data:
            funcionario.n_de_orden = form.num_resolucion.data

        db.session.add(nuevo_ascenso)
        db.session.commit()

        flash(f"Ascenso a '{form.jerarquia_nueva.data}' registrado correctamente para {funcionario.apellido_y_nombre}.", "success")
        return redirect(url_for("personal.detalle_personal", personal_id=funcionario.id))

    return render_template("registrar.html", form=form, funcionario=funcionario)