import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(page_title="Vehicles Dashboard", layout="wide")

# 1) Encabezado
st.header("Panel de anuncios de venta de coches")

# 2) Carga de datos (el CSV está en la raíz del proyecto)
csv_path = Path("vehicles_us.csv")
if not csv_path.exists():
    st.error(
        "No encontré 'vehicles_us.csv' junto a app.py. Colócalo en la raíz del proyecto.")
    st.stop()

car_data = pd.read_csv(csv_path)

st.write("Usa los controles para generar gráficos interactivos.")

# 3) Controles (botones)
col1, col2 = st.columns(2)
with col1:
    hist_button = st.button("Construir histograma (odometer)")
with col2:
    scatter_button = st.button("Construir dispersión (odometer vs price)")

# 4) Lógica de botones
if hist_button:
    st.write("Creación de un histograma para la columna 'odometer'")
    fig = go.Figure(data=[go.Histogram(x=car_data["odometer"])])
    fig.update_layout(title_text="Distribución del Odómetro")
    st.plotly_chart(fig, use_container_width=True)

if scatter_button:
    st.write("Relación entre 'odometer' y 'price'")
    fig = go.Figure(
        data=[go.Scatter(x=car_data["odometer"],
                         y=car_data["price"], mode="markers")]
    )
    fig.update_layout(title_text="Odómetro vs Precio")
    st.plotly_chart(fig, use_container_width=True)

# 5) (Opcional) Versión con checkboxes
with st.expander("Opcional: versión con casillas de verificación"):
    cb_hist = st.checkbox("Mostrar histograma (odometer)")
    cb_scatter = st.checkbox("Mostrar dispersión (odometer vs price)")

    if cb_hist:
        fig = go.Figure(data=[go.Histogram(x=car_data["odometer"])])
        fig.update_layout(title_text="Distribución del Odómetro (checkbox)")
        st.plotly_chart(fig, use_container_width=True)

    if cb_scatter:
        fig = go.Figure(
            data=[go.Scatter(x=car_data["odometer"],
                             y=car_data["price"], mode="markers")]
        )
        fig.update_layout(title_text="Odómetro vs Precio (checkbox)")
        st.plotly_chart(fig, use_container_width=True)
