import streamlit as st
import pandas as pd
import sqlite3
from config import DB_PATH

st.set_page_config(page_title="Dashboard Pedidos", layout="wide")

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM pedidos_consolidado", conn)
    conn.close()

    df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")
    return df


df = load_data()

st.title("📊 Dashboard de Pedidos")

# FILTROS
st.sidebar.header("Filtros")

rucs = ["Todos"] + sorted(df["RUC"].dropna().unique())
cats = ["Todas"] + sorted(df["Categoria"].dropna().unique())

ruc_sel = st.sidebar.selectbox("RUC", rucs)
cat_sel = st.sidebar.selectbox("Categoría", cats)

f_min = df["Fecha"].min()
f_max = df["Fecha"].max()

f_ini = st.sidebar.date_input("Fecha desde", f_min)
f_fin = st.sidebar.date_input("Fecha hasta", f_max)

# VALIDACIÓN
if f_ini > f_fin:
    st.warning("La fecha 'desde' no puede ser mayor que la fecha 'hasta'")
    st.stop()

# FILTRADO
df_f = df.copy()

if ruc_sel != "Todos":
    df_f = df_f[df_f["RUC"] == ruc_sel]

if cat_sel != "Todas":
    df_f = df_f[df_f["Categoria"] == cat_sel]

df_f = df_f[(df_f["Fecha"] >= pd.to_datetime(f_ini)) &
            (df_f["Fecha"] <= pd.to_datetime(f_fin))]
st.caption(f"Registros mostrados: {len(df_f)}")

# -----------------------------
# SIN RESULTADOS
# -----------------------------
if df_f.empty:
    st.info(
        "No hay datos para los filtros seleccionados. "
        "Intenta cambiar el rango de fechas, RUC o categoría."
    )
    st.stop()

# KPIs
c1,c2,c3,c4 = st.columns(4)
c1.metric("Pedidos", len(df_f))
c2.metric("Venta", round(df_f["Total_Venta"].sum(),2))
c3.metric("Costo", round(df_f["Total_Costo"].sum(),2))
c4.metric("Margen", round(df_f["Margen"].sum(),2))

# TABLA
st.dataframe(df_f[[
    "Fecha","RUC","Empresa","Producto",
    "Categoria","Cantidad","Total_Venta","Margen"
]])

# GRÁFICO
import plotly.express as px

st.subheader("Tendencia de ventas")

# -----------------------------
# AGRUPANDO
# -----------------------------
if cat_sel == "Todas":
    df_plot = df_f.groupby(["Fecha", "Categoria"], as_index=False)["Total_Venta"].sum()

    fig = px.line(
        df_plot,
        x="Fecha",
        y="Total_Venta",
        color="Categoria"
    )

else:
    df_plot = df_f.groupby("Fecha", as_index=False)["Total_Venta"].sum()

    fig = px.line(
        df_plot,
        x="Fecha",
        y="Total_Venta"
    )


st.plotly_chart(fig)