import os
from werkzeug.utils import secure_filename
from flask import current_app

def guardar_expediente_pdf(archivo, cedula):
    if not archivo:
        return None
    
    ext = archivo.filename.rsplit(".", 1)[1].lower()
    if ext != "pdf":
        raise ValueError("Formato no permitido. Debe ser PDF.")
        
    nombre_limpio = secure_filename(f"expediente_{cedula}.pdf")
    ruta_guardado = os.path.join(current_app.config["UPLOAD_FOLDER"], nombre_limpio)
    archivo.save(ruta_guardado)
    return nombre_limpio