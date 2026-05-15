import streamlit as st
import plotly.graph_objects as go
import numpy as np

# CONFIGURACIÓN DE PANTALLA ANCHA
st.set_page_config(page_title="MARIAN-CORE v11.0", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #050505; color: #00ff80; }
    .stApp { background: linear-gradient(180deg, #000000 0%, #001a0d 100%); }
    .status-card {
        background: rgba(0, 40, 20, 0.5);
        border: 1px solid #00ff80;
        padding: 15px;
        border-radius: 10px;
        font-family: 'Share Tech Mono', monospace;
    }
    .emergency-btn {
        background-color: #ff4b4b;
        color: white;
        border-radius: 5px;
        padding: 10px;
        text-align: center;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# ENCABEZADO
st.markdown("# 🛰️ MARIAN-CORE: DRILLING MISSION CONTROL")
st.write(f"**INGENIERA RESPONSABLE:** MARIAN LISBOA | **ESTADO:** OPERACIONAL")

# FILA 1: DATOS DE ENTRADA E INDICADORES RÁPIDOS
c1, c2, c3, c4 = st.columns(4)
with c1:
    arena = st.text_input("📍 FORMACIÓN:", "Arena B 6-9")
with c2:
    prof = st.number_input("DEPTH (FT TVD):", 1000, 20000, 8500)
with c3:
    st.metric("TEMP. ESTIMADA", f"{round(80 + (prof/100), 1)} °F", "+2.4")
with c4:
    st.metric("MARGEN DE VIAJE", "1.5 PPG", "-0.2")

st.write("---")

# DISTRIBUCIÓN PRINCIPAL
col_panel, col_3d, col_log = st.columns([1, 2.5, 1.2])

with col_panel:
    st.subheader("🛠️ REOLOGÍA")
    dens = st.slider("DENSIDAD (PPG)", 8.5, 19.0, 11.5)
    visco = st.slider("VISCO. MARSH (S)", 30, 100, 48)
    ph = st.slider("NIVEL DE pH", 7.0, 14.0, 9.5)
    
    st.markdown("---")
    st.markdown("#### 🧪 LAB REPORT")
    st.table({
        "TEST": ["P. Cedente", "Geles", "Cloruros"],
        "VALOR": [f"{visco-10}", "12/22", "1200 mg/l"],
        "ESTADO": ["✅", "✅", "⚠️"]
    })

with col_3d:
    st.markdown(f"#### 🌐 MAPA VOLUMÉTRICO DE PRESIÓN - {arena}")
    
    # Simulación de Presión con efecto de "Oleaje" (Surge & Swab)
    t = np.linspace(0, 48, 100)
    d = np.linspace(8, 20, 100)
    T, D = np.meshgrid(t, d)
    # Ecuación más "arrecha" para la gráfica
    Z = (D * 0.052 * prof / 1000) + (np.sin(T/4) * np.cos(D/3) * 0.8)

    fig = go.Figure(data=[go.Surface(
        z=Z, x=T, y=D,
        colorscale='Viridis',
        lighting=dict(ambient=0.3, diffuse=0.8, roughness=0.1, specular=2),
        contours={"z": {"show": True, "color": "white", "width": 3}}
    )])

    fig.update_layout(
        scene=dict(
            xaxis_title='TIEMPO (H)', yaxis_title='DENSIDAD (PPG)', zaxis_title='K-PSI',
            bgcolor='black'
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        height=600,
        paper_bgcolor='black'
    )
    st.plotly_chart(fig, use_container_width=True)

with col_log:
    st.subheader("📟 TELEMETRÍA")
    presion = round(dens * 0.052 * prof, 0)
    
    # GAUGE DE PRESIÓN
    fig_g = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = presion,
        gauge = {'axis': {'range': [0, 15000]}, 'bar': {'color': "#00ff80"}},
        title = {'text': "PRES. HIDROSTÁTICA", 'font': {'size': 14}}
    ))
    fig_g.update_layout(height=250, paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
    st.plotly_chart(fig_g, use_container_width=True)

    st.markdown("#### 🤖 MARIAN-AI LOGS")
    st.markdown(f"""
    <div class="status-card">
    > INICIALIZANDO SCAN...<br>
    > DETECTADA ARENA: {arena}<br>
    > VERIFICANDO HIDROSTÁTICA...<br>
    > <span style="color:white;">STATUS:</span> <span style="color:#00ff80;">ESTABLE</span><br>
    > RECOMENDACIÓN: MANTENER DENSIDAD.
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    if st.button("🚨 ACTIVAR PROTOCOLO DE CIERRE"):
        st.error("!!! KICK DETECTADO - CERRANDO PREVENTORAS !!!")
        st.snow()

# FOOTER
st.write("---")
st.caption(f"MARIAN-CORE v11.0 | UNIVERSIDAD DE ORIENTE | SISTEMA DE CONTROL DE POZOS")R