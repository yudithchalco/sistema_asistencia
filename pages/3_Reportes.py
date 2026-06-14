import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime
from io import BytesIO

st.title("📊 Reportes")

# ------------------------------------
# CONEXIÓN
# ------------------------------------
conn = sqlite3.connect("asistencia.db")

# ------------------------------------
# FILTRO DE FECHA
# ------------------------------------
fecha_seleccionada = st.date_input(
    "Seleccione una fecha",
    datetime.now()
)

fecha_seleccionada = fecha_seleccionada.strftime("%Y-%m-%d")

# ------------------------------------
# LEER REGISTROS
# ------------------------------------
query = """
SELECT *
FROM asistencia
WHERE fecha = ?
"""

df = pd.read_sql_query(
    query,
    conn,
    params=(fecha_seleccionada,)
)

# ------------------------------------
# MOSTRAR TABLA
# ------------------------------------
st.subheader("Detalle")

st.dataframe(
    df,
    use_container_width=True
)

# ------------------------------------
# RESUMEN
# ------------------------------------
if not df.empty:

    asistio = len(df[df["estado"] == "ASISTIÓ"])
    tardanza = len(df[df["estado"] == "TARDANZA"])
    falta = len(df[df["estado"] == "FALTA"])
    vacaciones = len(df[df["estado"] == "VACACIONES"])
    descanso = len(df[df["estado"] == "DESCANSO MÉDICO"])
    comision = len(df[df["estado"] == "COMISIÓN"])
    otro = len(df[df["estado"] == "OTRO"])

    st.subheader("Resumen Diario")

    col1, col2, col3 = st.columns(3)

    col1.metric("Asistieron", asistio)
    col2.metric("Tardanzas", tardanza)
    col3.metric("Faltas", falta)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Vacaciones", vacaciones)
    col2.metric("Descanso Médico", descanso)
    col3.metric("Comisión", comision)
    col4.metric("Otro", otro)

# ------------------------------------
# DESCARGAR EXCEL
# ------------------------------------
if not df.empty:

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            index=False,
            sheet_name="Reporte"
        )

    st.download_button(
        label="📥 Descargar Excel",
        data=output.getvalue(),
        file_name=f"Reporte_{fecha_seleccionada}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

else:

    st.warning("No existen registros para esa fecha.")