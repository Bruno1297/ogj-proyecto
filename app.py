import streamlit as st
import pandas as pd
import plotly.express as px

# Configuracion
st.set_page_config(page_title="Modernizacion OGJ Rosario", layout="wide")

st.title("Proyecto de Modernizacion: OGJ Rosario")
st.markdown("### Sistema Inteligente de Captura y Analisis de Datos")
st.markdown("**Presentado por:** Prosecretaria | **Herramientas:** Ecosistema Google + Python")
st.divider()

# Pestañas
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Problema", 
    "2. Modulos", 
    "3. Base de Datos", 
    "4. Tablero", 
    "5. Implementacion"
])

with tab1:
    st.header("El Desafio Actual")
    st.write("Falta de metricas y problemas de trazabilidad con la grilla MRBS.")

with tab2:
    st.header("Estructura de la Plantilla")
    
    with st.expander("Modulo A: Identificacion y Clasificacion"):
        st.markdown("* **CUIJ:** Texto corto con validacion de formato.\n* **Tribunal:** Unipersonal / Pluripersonal.\n* **Fiscal Interviniente:** Menu desplegable.\n* **Defensa:** Publica / Privada.")
        
    with st.expander("Modulo B: Datos del Imputado"):
        st.markdown("* **Genero y Edad:** Rango etario para perfilacion.\n* **Instruccion / Ocupacion:** Nivel educativo y laboral.\n* **Banda:** Pertenencia a banda criminal.\n* **Antecedentes:** Primario o Reincidente.")
        
    with st.expander("Modulo C: Metricas de Juicio"):
        st.markdown("* **Testigos:** Ofrecidos vs Rendidos (Mide inflacion de prueba).\n* **Dias de Juicio:** Agendados vs Realizados.\n* **Delito y Zona:** Tipo penal y distrito del hecho.")
        
    with st.expander("Modulo D: Resultados y Plazos"):
        st.markdown("* **Fallo:** Absuelto / Condenado.\n* **Prescripcion:** Control de vencimientos.\n* **Libertad:** Vencimiento de Prision Preventiva.")

with tab3:
    st.header("Planilla Maestra de Datos")
    datos_crudos = pd.DataFrame({
        "CUIJ": ["21-08543210-9", "21-07654321-8", "21-08112233-7"],
        "Tribunal": ["Unipersonal", "Pluripersonal", "Unipersonal"],
        "Delito": ["Robo", "Homicidio", "Estafa"],
        "Testigos_Ofrecidos": [12, 25, 5],
        "Testigos_Rendidos": [4, 18, 5]
    })
    st.dataframe(datos_crudos, use_container_width=True)

with tab4:
    st.header("Tablero de Control en Tiempo Real")
    datos_prueba = pd.DataFrame({
        "Distrito": ["Centro", "Sur", "Noroeste", "Oeste", "Norte", "Sudoeste"],
        "Juicios_Realizados": [45, 38, 30, 25, 20, 15]
    })
    fig1 = px.bar(datos_prueba, x="Distrito", y="Juicios_Realizados", title="Juicios Orales por Zona del Hecho", color="Juicios_Realizados")
    st.plotly_chart(fig1, use_container_width=True)

with tab5:
    st.header("Hoja de Ruta")
    st.success("1. Diseño de formulario y validacion.")
    st.success("2. Prueba piloto en audiencias.")