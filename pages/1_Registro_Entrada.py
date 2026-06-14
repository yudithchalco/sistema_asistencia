import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

st.title("📋 Registro de Entrada")

# ---------------------------------
# BASE DE DATOS
# ---------------------------------
conn = sqlite3.connect("asistencia.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS asistencia (
    fecha TEXT,
    dni TEXT,
    nombre TEXT,
    hora_entrada TEXT,
    estado TEXT,
    minutos_tardanza INTEGER,
    observacion TEXT,
    hora_salida TEXT,
    horas_trabajadas REAL,
    horas_extras REAL
)
""")

conn.commit()

# ---------------------------------
# LEER TRABAJADORES
# ---------------------------------
trabajadores = pd.read_excel("trabajadores.xlsx")

trabajadores["DNI"] = trabajadores["DNI"].astype(str)

# ---------------------------------
# SELECCIONAR TRABAJADOR
# ---------------------------------
nombre = st.selectbox(
    "Seleccione trabajador",
    sorted(trabajadores["NOMBRE"])
)

fila = trabajadores[
    trabajadores["NOMBRE"] == nombre
]

dni = fila.iloc[0]["DNI"]

st.write("DNI:", dni)
st.write("Servicio:", fila.iloc[0]["SERVICIO"])
st.write("Sede:", fila.iloc[0]["SEDE OPERATIVA"])

estado_manual = st.selectbox(
    "Estado",
    [
        "ASISTIÓ",
        "FALTA",
        "VACACIONES",
        "DESCANSO MÉDICO",
        "COMISIÓN",
        "OTRO"
    ]
)

observacion = st.text_input(
    "Observación"
)

if st.button("Registrar Entrada"):

    ahora = datetime.now()

    fecha = ahora.strftime("%Y-%m-%d")

    hora_entrada = ahora.strftime("%H:%M")

    hora_referencia = datetime.strptime(
        fecha + " 08:30",
        "%Y-%m-%d %H:%M"
    )

    minutos_tardanza = 0
    estado_final = estado_manual

    if estado_manual == "ASISTIÓ":

        diferencia = int(
            (ahora - hora_referencia).total_seconds() / 60
        )

        if diferencia > 0:
            estado_final = "TARDANZA"
            minutos_tardanza = diferencia

    cursor.execute("""
    INSERT INTO asistencia
    VALUES (?,?,?,?,?,?,?,?,?,?)
    """,
    (
        fecha,
        dni,
        nombre,
        hora_entrada,
        estado_final,
        minutos_tardanza,
        observacion,
        None,
        None,
        None
    ))

    conn.commit()

    st.success("Entrada registrada correctamente")

    st.write("Hora entrada:", hora_entrada)
    st.write("Estado:", estado_final)

    if minutos_tardanza > 0:
        st.warning(
            f"Tardanza: {minutos_tardanza} minutos"
        )