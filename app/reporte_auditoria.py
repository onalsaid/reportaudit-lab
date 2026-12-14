"""Lógica de negocio del servicio ReportAudit."""

import hashlib
import os
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path

import yaml


NOTIFICATION_API_KEY = os.environ.get("REPORTAUDIT_NOTIFICATION_API_KEY", "")
SMTP_PASSWORD = os.environ.get("REPORTAUDIT_SMTP_PASSWORD", "")

RUTA_DB = Path(__file__).resolve().parent.parent / "reportes.db"


def cargar_configuracion(ruta_config):
    """Carga la configuración YAML del servicio."""
    with open(ruta_config, encoding="utf-8") as archivo:
        return yaml.safe_load(archivo)


def buscar_reportes_cliente(nombre_cliente, ruta_db=RUTA_DB):
    """Devuelve los reportes asociados a un cliente."""
    with closing(sqlite3.connect(ruta_db)) as conexion:
        cursor = conexion.execute(
            "SELECT * FROM reportes WHERE cliente = ?",
            (nombre_cliente,),
        )
        return cursor.fetchall()


def nombre_html_valido(nombre_archivo):
    """Acepta un nombre HTML simple, sin rutas ni espacios."""
    if len(nombre_archivo) > 251 or not nombre_archivo.endswith(".html"):
        return False

    nombre_base = nombre_archivo[:-5]
    if not nombre_base or not nombre_base.isascii():
        return False

    if not (nombre_base[0].isalnum() or nombre_base[0] == "_"):
        return False

    return all(caracter.isalnum() or caracter in "_.-" for caracter in nombre_base)


def convertir_a_pdf(nombre_archivo):
    """Solicita la conversión de un archivo HTML a PDF."""
    if not nombre_html_valido(nombre_archivo):
        raise ValueError("Nombre de archivo no válido")

    salida = nombre_archivo + ".pdf"
    try:
        resultado = subprocess.run(
            ["wkhtmltopdf", nombre_archivo, salida],
            check=False,
        )
        if resultado.returncode != 0:
            print("Aviso: la conversión a PDF no terminó correctamente.")
    except FileNotFoundError:
        print("Aviso: wkhtmltopdf no está instalado; no se generó el PDF.")
    return salida


def hash_password_legacy(password):
    """Deriva un hash de contraseña con una sal aleatoria."""
    sal = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), sal, 600_000)
    return sal.hex() + ":" + derivado.hex()


def notificar_cliente(email, mensaje):
    """Registra el estado de configuración de la notificación simulada."""
    estado = "configurada" if NOTIFICATION_API_KEY else "sin configurar"
    print(f"[NotifyAPI] Clave de notificación: {estado}.")
    return True