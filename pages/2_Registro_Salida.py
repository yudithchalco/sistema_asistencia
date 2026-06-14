import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

st.title("📤 Registro de Salida")

# ---------------------------------
# BASE DE DATOS
# ---------------------------------
conn = sqlite3.connect("asistencia.db")
cursor = conn.cursor()

# ---------------------------------
# TRABAJADORES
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

observacion_salida = st.text_input(
    "Observación de salida"
)

if st.button("Registrar Salida"):

    fecha_actual = datetime.now().strftime("%Y-%m-%d")

    hora_actual = datetime.now()

    cursor.execute("""
    SELECT hora_entrada
    FROM asistencia
    WHERE nombre = ?
    AND fecha = ?
    """,
    (
        nombre,
        fecha_actual
    ))

    resultado = cursor.fetchone()

    if resultado:

        hora_entrada = resultado[0]

        entrada = datetime.strptime(
            fecha_actual + " " + hora_entrada,
            "%Y-%m-%d %H:%M"
        )

        horas_trabajadas = round(
            (hora_actual - entrada).total_seconds() / 3600,
            2
        )

        salida_oficial = datetime.strptime(
            fecha_actual + " 17:00",
            "%Y-%m-%d %H:%M"
        )

        horas_extras = 0

        if hora_actual > salida_oficial:

            horas_extras = round(
                (hora_actual - salida_oficial).total_seconds() / 3600,
                2
            )

        cursor.execute("""
        UPDATE asistencia
        SET hora_salida = ?,
            horas_trabajadas = ?,
            horas_extras = ?,
            observacion = observacion || ' | ' || ?
        WHERE nombre = ?
        AND fecha = ?
        """,
        (
            hora_actual.strftime("%H:%M"),
            horas_trabajadas,
            horas_extras,
            observacion_salida,
            nombre,
            fecha_actual
        ))

        conn.commit()

        st.success("Salida registrada correctamente")

        st.write(
            "Hora salida:",
            hora_actual.strftime("%H:%M")
        )

        st.write(
            "Horas trabajadas:",
            horas_trabajadas
        )

        st.write(
            "Horas extras:",
            horas_extras
        )

    else:

        st.error(
            "Primero debe registrarse la entrada."
        )