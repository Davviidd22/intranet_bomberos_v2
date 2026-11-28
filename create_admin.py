import getpass
from app import create_app, db
from app.models import Usuario, Personal

app = create_app()

with app.app_context():
    db.create_all()

    email = input("Ingresa tu Correo Electrónico: ").strip().lower()
    cedula = input("Ingresa tu Cédula: ").strip()

    if Usuario.query.filter((Usuario.email == email) | (Usuario.cedula == cedula)).first():
        print("Ya existe un usuario con ese correo o cédula.")
    else:
        nombre = input("Ingresa tu Apellido y Nombre: ").strip()
        password = getpass.getpass("Ingresa tu Contraseña: ")

        usuario = Usuario(email=email, cedula=cedula, rol="admin", activo=True)
        usuario.set_password(password)
        db.session.add(usuario)
        db.session.flush()

        personal = Personal(
            usuario_id=usuario.id,
            cedula_identidad=cedula,
            apellido_y_nombre=nombre,
            correo_electronico=email,
            jerarquia="General de Brigada",
            activo=True
        )
        db.session.add(personal)
        db.session.commit()
        print(f"Administrador '{nombre}' ({email}) creado con éxito.")