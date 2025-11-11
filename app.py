import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Análisis de Vehículos", layout="wide")

st.title("🚗 Análisis de anuncios de venta de vehículos en EE. UU.")
st.write("Haz clic en el botón para generar un histograma con los datos del archivo `vehicles_us.csv`.")

car_data = pd.read_csv("vehicles_us.csv")

hist_button = st.button("Construir histograma")

if hist_button:
    st.write("Creación de un histograma para el conjunto de datos de anuncios de venta de coches")
    fig = px.histogram(car_data, x="odometer", title="Distribución del odómetro")
    st.plotly_chart(fig, use_container_width=True)
