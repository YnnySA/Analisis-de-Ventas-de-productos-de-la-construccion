import streamlit as st
import pandas as pd
import os
import plotly.express as px

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    layout="wide",
    page_title="Análisis de Ventas Multi-Empresa",
    page_icon="📊"
)

# --- FUNCIONES AUXILIARES ---

def procesar_archivo(archivo):
    """Procesa un único archivo subido y devuelve un DataFrame limpio."""
    nombre_empresa = os.path.splitext(archivo.name)[0]
    df = pd.read_excel(archivo, decimal=',')
    
    df['Empresa_Cliente'] = nombre_empresa
    df = df.rename(columns={
        'Número': 'Nro_Factura', 'Importe ': 'Total_Factura', 'Importe .1': 'Importe',
        'Cant.': 'Cantidad', 'Descripción': 'Producto', 'Precio ': 'Precio'
    })
    df['Fecha'] = pd.to_datetime(df['Fecha'], dayfirst=True).dt.strftime('%d-%m-%Y')
    df['Producto'] = df['Producto'].astype('category')
    
    df_final = df[[
        'Empresa_Cliente', 'Nro_Factura', 'Fecha', 'Producto', 
        'Cantidad', 'UM', 'Precio', 'Importe'
    ]]
    return df_final

# --- INICIALIZAR ESTADO DE SESIÓN ---
# 'datos_empresas' guardará un diccionario: {'NombreEmpresa': DataFrame}
if 'datos_empresas' not in st.session_state:
    st.session_state.datos_empresas = {}

# --- BARRA LATERAL (PANEL DE CONTROL) ---
st.sidebar.title("📂 Panel de Control")

# Widget para subir múltiples archivos
archivos_subidos = st.sidebar.file_uploader(
    "Sube uno o más reportes de Excel",
    type=['xlsx'],
    accept_multiple_files=True
)

# Si se suben archivos, los procesamos y guardamos en el estado de la sesión
if archivos_subidos:
    for archivo in archivos_subidos:
        nombre_empresa = os.path.splitext(archivo.name)[0]
        # Solo procesamos si el archivo no se ha cargado ya
        if nombre_empresa not in st.session_state.datos_empresas:
            with st.spinner(f"Procesando {nombre_empresa}..."):
                df_procesado = procesar_archivo(archivo)
                st.session_state.datos_empresas[nombre_empresa] = df_procesado
                st.sidebar.success(f"✅ {nombre_empresa} cargado.")
            # Forzar un rerun para que la UI se actualice inmediatamente
            st.rerun()

# --- LÓGICA PRINCIPAL DE LA PÁGINA ---
st.title("📊 Dashboard de Análisis de Ventas Multi-Empresa")

# Si no hay datos, mostramos un mensaje informativo
if not st.session_state.datos_empresas:
    st.info("Por favor, sube al menos un reporte desde el panel de la izquierda para comenzar.")

# Si hay datos, mostramos el dashboard
else:
    # --- SELECCIÓN DE VISTA EN LA BARRA LATERAL ---
    st.sidebar.markdown("---")
    vista_seleccionada = st.sidebar.radio(
        "Tipo de Análisis:",
        ("Análisis Individual", "Análisis Comparativo")
    )

    # --- VISTA DE ANÁLISIS INDIVIDUAL ---
    if vista_seleccionada == "Análisis Individual":
        empresas = list(st.session_state.datos_empresas.keys())
        empresa_seleccionada = st.sidebar.selectbox(
            "Selecciona una empresa para analizar:",
            empresas
        )
        
        # Obtenemos el DataFrame de la empresa seleccionada
        df_empresa = st.session_state.datos_empresas[empresa_seleccionada]
        
        st.header(f"Análisis de: {empresa_seleccionada}")
        
        # KPIs
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("💰 Ingreso Total", f"${df_empresa['Importe'].sum():,.0f}".replace(',', 'X').replace('.', ',').replace('X', '.'))
        with col2:
            st.metric("📄 N° de Facturas", df_empresa['Nro_Factura'].nunique())
        with col3:
            st.metric("📦 Productos Vendidos", df_empresa['Producto'].nunique())
        
        st.markdown("---")
        
        # Gráficos
        col_graf1, col_graf2 = st.columns(2)
        with col_graf1:
            st.subheader("🏆 Top 5 Productos por Ingresos")
            top_ingresos = df_empresa.groupby('Producto')['Importe'].sum().sort_values(ascending=False).head(5).reset_index()
            fig = px.bar(top_ingresos, x='Importe', y='Producto', orientation='h', text='Importe')
            fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=400)
            fig.update_xaxes(tickformat=",.", tickprefix="$")
            st.plotly_chart(fig, use_container_width=True)
            
        with col_graf2:
            st.subheader("📦 Top 5 Productos por Cantidad")
            top_cantidad = df_empresa.groupby('Producto')['Cantidad'].sum().sort_values(ascending=False).head(5).reset_index()
            fig = px.bar(top_cantidad, x='Cantidad', y='Producto', orientation='h', text='Cantidad', color_discrete_sequence=px.colors.qualitative.Set2)
            fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=400)
            fig.update_xaxes(tickformat=",.")
            st.plotly_chart(fig, use_container_width=True)

        st.subheader("📈 Distribución del Importe de las Facturas")
        importes_factura = df_empresa.groupby('Nro_Factura')['Importe'].sum().reset_index()
        fig = px.histogram(importes_factura, x='Importe', marginal='box', nbins=30)
        fig.update_xaxes(tickformat=",.", tickprefix="$")
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Tabla de Datos Scrolleable
        st.subheader("📋 Registro de Facturas")
        st.dataframe(df_empresa, use_container_width=True, height=400)

    # --- VISTA DE ANÁLISIS COMPARATIVO ---
    else:
        st.header("📈 Análisis Comparativo entre Empresas")
        
        # Creamos un DataFrame consolidado para comparar
        df_consolidado = pd.concat(st.session_state.datos_empresas.values(), ignore_index=True)
        
        # Gráfico 1: Ingresos Totales por Empresa
        st.subheader("💰 Ingresos Totales por Empresa")
        ingresos_totales = df_consolidado.groupby('Empresa_Cliente')['Importe'].sum().sort_values(ascending=False).reset_index()
        fig = px.bar(ingresos_totales, x='Importe', y='Empresa_Cliente', orientation='h', text='Importe')
        fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=400)
        fig.update_xaxes(tickformat=",.", tickprefix="$")
        st.plotly_chart(fig, use_container_width=True)
        
        # Gráfico 2: Top 5 Productos (consolidado)
        st.subheader("🏆 Top 5 Productos Más Vendidos (Global)")
        top_productos_global = df_consolidado.groupby('Producto')['Importe'].sum().sort_values(ascending=False).head(5).reset_index()
        fig = px.bar(top_productos_global, x='Importe', y='Producto', orientation='h', text='Importe')
        fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=400)
        fig.update_xaxes(tickformat=",.", tickprefix="$")
        st.plotly_chart(fig, use_container_width=True)
        
        # Tabla Comparativa
        st.subheader("📊 Tabla Comparativa de KPIs")
        kpis_comparativos = df_consolidado.groupby('Empresa_Cliente').agg(
            Ingreso_Total=('Importe', 'sum'),
            Num_Facturas=('Nro_Factura', 'nunique'),
            Num_Productos=('Producto', 'nunique')
        ).reset_index()
        
        # Formatear las columnas numéricas para la tabla
        kpis_comparativos['Ingreso_Total'] = kpis_comparativos['Ingreso_Total'].apply(
            lambda x: f"${x:,.0f}".replace(',', 'X').replace('.', ',').replace('X', '.')
        )
        
        st.dataframe(kpis_comparativos, use_container_width=True)