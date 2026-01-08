import streamlit as st
import pandas as pd

st.set_page_config(page_title="MauleTech Pro Analytics", layout="wide")

# Título y Estilo
st.title("🚀 MauleTech Pro: Automatización de Inventarios")
st.markdown("### El sistema que ordena tu caos en un clic")

# 1. BOTÓN PARA SUBIR EL EXCEL O CSV
archivo_subido = st.file_uploader("Elige tu archivo de inventario (Excel o CSV)", type=['csv', 'xlsx'])

if archivo_subido is not None:
    try:
        # Leer el archivo dependiendo de la extensión
        if archivo_subido.name.endswith('.csv'):
            df = pd.read_csv(archivo_subido)
        else:
            df = pd.read_excel(archivo_subido)
        
        st.success("✅ ¡Datos cargados con éxito!")

        # 2. SELECTOR INTELIGENTE (Esto es lo nuevo)
        st.markdown("---")
        st.subheader("🛠️ Configura tus columnas")
        st.info("Dime cómo se llaman tus columnas en este archivo:")
        
        c1, c2, c3 = st.columns(3)
        
        with c1:
            col_producto = st.selectbox("¿Cuál es la columna de PRODUCTO?", df.columns)
        with c2:
            col_stock = st.selectbox("¿Cuál es la columna de STOCK?", df.columns)
        with c3:
            col_precio = st.selectbox("¿Cuál es la columna de PRECIO?", df.columns)

        st.markdown("---")

        # 3. GENERACIÓN DEL REPORTE MAESTRO
        if st.button("🔥 GENERAR REPORTE MAULETECH"):
            
            # Columnas de métricas y visualización
            col_m1, col_m2 = st.columns(2)
            
            with col_m1:
                st.subheader("Vista Previa")
                st.dataframe(df[[col_producto, col_stock, col_precio]])

            with col_m2:
                st.subheader("💰 Valorización")
                # Cálculo dinámico basado en las columnas elegidas
                total_plata = (pd.to_numeric(df[col_precio]) * pd.to_numeric(df[col_stock])).sum()
                st.metric(label="Capital Total en Bodega", value=f"${total_plata:,.0f}")

            # 4. GRÁFICO AUTOMÁTICO
            st.subheader("📊 Análisis de Stock")
            st.bar_chart(data=df, x=col_producto, y=col_stock)
            
            # Alerta Roja Automática
            bajo_stock = df[pd.to_numeric(df[col_stock]) < 5]
            if not bajo_stock.empty:
                st.error(f"⚠️ PRODUCTOS EN NIVEL CRÍTICO (Menos de 5 unidades):")
                st.write(bajo_stock[[col_producto, col_stock]])
            else:
                st.success("✅ Todo el stock está en niveles saludables.")

    except Exception as e:
        st.error(f"Hubo un error al procesar: {e}")

else:
    st.info("Esperando que subas un archivo... (Prueba con cualquier Excel que tengas por ahí)")