-- Ejecutar una sola vez en MySQL para crear la base de datos.
-- Las tablas las crea automaticamente SQLAlchemy (ver create_admin.py).

CREATE DATABASE IF NOT EXISTS intranet_bomberos
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'usuario_mysql'@'localhost' IDENTIFIED BY 'clave_mysql';
GRANT ALL PRIVILEGES ON intranet_bomberos.* TO 'usuario_mysql'@'localhost';
FLUSH PRIVILEGES;
