import sqlite3
import pandas as pd
from datetime import datetime

# ------------------------------------
# CONEXIÓN
# ------------------------------------
conn = sqlite3.connect("asistencia.db")

fecha_actual = datetime.now().strftime("%Y-%m-%d")

# ------------------------------------
# LEER REGISTROS DEL DÍA
# ------------------------------------
query = """
SELECT *
FROM asistencia
WHERE fecha = ?
"""

df = pd.read_sql_query(
    query,
    conn,
    params=(fecha_actual,)
)

# ------------------------------------
# RESUMEN
# ------------------------------------
asistio = len(df[df["estado"] == "ASISTIÓ"])
tardanza = len(df[df["estado"] == "TARDANZA"])
falta = len(df[df["estado"] == "FALTA"])
vacaciones = len(df[df["estado"] == "VACACIONES"])
descanso = len(df[df["estado"] == "DESCANSO MÉDICO"])

mensaje = f"""
📋 REPORTE DE ASISTENCIA

Fecha: {fecha_actual}

✅ Asistieron: {asistio}
⏰ Tardanzas: {tardanza}
❌ Faltas: {falta}
🏖 Vacaciones: {vacaciones}
🩺 Descanso Médico: {descanso}

Sistema de Asistencia
"""

print(mensaje)