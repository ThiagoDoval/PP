import pandas as pd
import streamlit as st

# --- Dataset 1: Lagos ---
lagos = pd.read_csv('lagos_arg.csv')

st.title("Parte 1")
st.header("Datos del dataset: Lagos")

filas, columnas = lagos.shape
with st.expander("¿Cuántas filas y columnas tiene el dataset?"):
    st.write(f'Tiene {filas} filas y {columnas} columnas')

nombres_ubic = lagos['Sup Tamaño'].unique()
cant_ubic = len(nombres_ubic)

with st.expander("¿Cuántos son los valores únicos de la columna **Sup Tamaño**?"):
    st.write(cant_ubic)

with st.expander("¿Cuáles son los valores únicos de la columna **Sup Tamaño**?"):
    st.write(nombres_ubic)

with st.expander("¿Cuáles son los nombres de las columnas?"):
    st.write(lagos.columns)

# --- Dataset 2: Aeropuertos ---
airports = pd.read_csv('ar-airports.csv')

st.header("Datos del dataset: Aeropuertos")

filas, columnas = airports.shape
with st.expander("¿Cuántas filas y columnas tiene el dataset?"):
    st.write(f'Tiene {filas} filas y {columnas} columnas')

nombres_long = airports['longitude_deg'].unique()
cant_long = len(nombres_long)

with st.expander("¿Cuántos son los valores únicos de la columna **longitude_deg**?"):
    st.write(cant_long)

with st.expander("¿Cuáles son los valores únicos de la columna **longitude_deg**?"):
    st.write(nombres_long)

with st.expander("¿Cuáles son los nombres de las columnas?"):
    st.write(airports.columns)




        