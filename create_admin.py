from app import create_app, db
from app.models import Usuario, Personal

app = create_app()

with app.app_context():
    db.create_all()
    
    cedula_admin = "12345678"
    
    usuario = Usuario.query.filter_by(cedula=cedula_admin).first()
    if not usuario:
        usuario = Usuario(cedula=cedula_admin, rol="admin", activo=True)
        usuario.set_password("admin123")
        db.session.add(usuario)
        db.session.flush()

        personal = Personal(
            usuario_id=usuario.id,
            cedula_identidad=cedula_admin,
            apellido_y_nombre="Administrador Sistema",
            jerarquia="General de Brigada",
            activo=True
        )
        db.session.add(personal)
        db.session.commit()
        print(f"✅ Administrador creado con éxito (Cédula: {cedula_admin} | Clave: admin123)")
    else:
        print("ℹ️ El usuario administrador ya existe.")