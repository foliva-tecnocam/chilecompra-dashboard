import streamlit as st
import requests
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="ChileCompra Dashboard", layout="wide")
st.title("🚀 Mi Dashboard ChileCompra")

# Ticket API
TICKET = st.sidebar.text_input("Ticket API Mercado Público", type="password", value="")

if not TICKET:
    st.warning("Por favor ingresa tu Ticket de la API")
    st.stop()

# Sidebar
st.sidebar.header("Navegación")
pagina = st.sidebar.radio("Ir a:", ["Búsqueda General", "Buscar por RUT", "Mis Seguimientos"])

# Búsqueda General
if pagina == "Búsqueda General":
    st.header("Búsqueda de Licitaciones")
    col1, col2 = st.columns(2)
    with col1:
        fecha = st.date_input("Fecha", datetime.today())
    fecha_str = fecha.strftime("%d%m%Y")
    
    if st.button("🔍 Buscar Licitaciones del día"):
        with st.spinner("Buscando en Mercado Público..."):
            url = f"https://api.mercadopublico.cl/servicios/v1/publico/licitaciones.json?fecha={fecha_str}&ticket={TICKET}"
            resp = requests.get(url)
            if resp.status_code == 200:
                data = resp.json()
                if "Listado" in data:
                    df = pd.DataFrame(data["Listado"])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No se encontraron licitaciones")
            else:
                st.error("Error al conectar con la API")

# Buscar por RUT
if pagina == "Buscar por RUT":
    st.header("Búsqueda por RUT de Proveedor")
    rut = st.text_input("Ingresa RUT (ejemplo: 76.123.456-7)")
    if st.button("Buscar Proveedor"):
        if rut:
            url = f"https://api.mercadopublico.cl/servicios/v1/Publico/Empresas/BuscarProveedor?rutempresaproveedor={rut}&ticket={TICKET}"
            resp = requests.get(url)
            st.json(resp.json())

# Mis Seguimientos (por ahora vacío)
if pagina == "Mis Seguimientos":
    st.header("📌 Mis Seguimientos")
    st.info("Esta sección se activará pronto...")

st.caption("Sistema creado con Streamlit + Railway")
