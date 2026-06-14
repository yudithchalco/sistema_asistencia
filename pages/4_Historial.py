import streamlit as st
import pandas as pd
import sqlite3

st.title("📚 Historial")

# -----------------------------------
# CONEXIÓN
# -----------------------------------
conn = sqlite3.connect("asistencia.db")

# -----------------------------------
# FILTRO
# -----------------------------------
opcion = st.radio(
    "Buscar por:",
    ["DNI", "Nombre"]
)

if opcion == "DNI":
    valor = st.text_input("Ingrese DNI")

    if valor:

        query = """
        SELECT *
        FROM asistencia
        WHERE dni = ?
        """

        df = pd.read_sql_query(
            query,
            conn,
            params=(valor,)
        )

else:

    valor = st.text_input("Ingrese nombre")

    if valor:

        query = """
        SELECT *
        FROM asistencia
        WHERE nombre LIKE ?
        """

        df = pd.read_sql_query(
            query,
            conn,
            params=(f"%{valor}%",)
        )

# -----------------------------------
# MOSTRAR RESULTADOS
# -----------------------------------
if "df" in locals():

    st.subheader("Historial")

    st.dataframe(
        df,
        use_container_width=True
    )

    if not df.empty:

        total_asistio = len(
            df[df["estado"] == "ASISTIÓ"]
        )

        total_tardanza = len(
            df[df["estado"] == "TARDANZA"]
        )

        total_falta = len(
            df[df["estado"] == "FALTA"]
        )

        horas_extras = (
            df["horas_extras"]
            .fillna(0)
            .sum()
        )

        st.subheader("Resumen")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Asistencias",
            total_asistio
        )

        col2.metric(
            "Tardanzas",
            total_tardanza
        )

        col3.metric(
            "Faltas",
            total_falta
        )

        col4.metric(
            "Horas Extras",
            round(horas_extras, 2)
        )

    else:

        st.warning("No se encontraron registros.")