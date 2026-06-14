import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.title("📈 Dashboard")

# -------------------------
# CONEXIÓN
# -------------------------
conn = sqlite3.connect("asistencia.db")

df = pd.read_sql_query(
    "SELECT * FROM asistencia",
    conn
)

if df.empty:

    st.warning("No existen registros.")

else:

    # -------------------------
    # RESUMEN GENERAL
    # -------------------------
    total_registros = len(df)

    total_asistio = len(
        df[df["estado"] == "ASISTIÓ"]
    )

    total_tardanza = len(
        df[df["estado"] == "TARDANZA"]
    )

    total_falta = len(
        df[df["estado"] == "FALTA"]
    )

    total_horas_extras = (
        df["horas_extras"]
        .fillna(0)
        .sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Registros",
        total_registros
    )

    col2.metric(
        "Asistencias",
        total_asistio
    )

    col3.metric(
        "Tardanzas",
        total_tardanza
    )

    col4.metric(
        "Horas Extras",
        round(total_horas_extras,2)
    )

    # -------------------------
    # GRÁFICO DE ESTADOS
    # -------------------------
    st.subheader("Distribución de Estados")

    estados = (
        df["estado"]
        .value_counts()
        .reset_index()
    )

    estados.columns = [
        "Estado",
        "Cantidad"
    ]

    fig1 = px.pie(
        estados,
        names="Estado",
        values="Cantidad"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # -------------------------
    # TARDANZAS POR PERSONA
    # -------------------------
    st.subheader("Cantidad de Tardanzas")

    tardanzas = (
        df[df["estado"]=="TARDANZA"]
        .groupby("nombre")
        .size()
        .reset_index(name="Cantidad")
    )

    if len(tardanzas) > 0:

        fig2 = px.bar(
            tardanzas,
            x="nombre",
            y="Cantidad"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # -------------------------
    # HORAS EXTRAS
    # -------------------------
    st.subheader("Horas Extras Acumuladas")

    extras = (
        df.groupby("nombre")["horas_extras"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        extras,
        x="nombre",
        y="horas_extras"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # -------------------------
    # TABLA GENERAL
    # -------------------------
    st.subheader("Tabla General")

    st.dataframe(
        df,
        use_container_width=True
    )