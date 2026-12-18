<write_to_file>
<path>app.py</path>
<content>"""
Plataforma Educativa IA - Carrusel de 10 Aplicaciones
Evento Universitario - Medellin, Colombia
"""
import streamlit as st
from datetime import datetime

st.set_page_config(
page_title="Plataforma Educativa IA",
page_icon="🎓",
layout="wide",
initial_sidebar_state="collapsed"
)
Inicializar estado
if 'metrics' not in st.session_state:
st.session_state.metrics = {
'01': {'name': 'Math Quest', 'visits': 0},
'02': {'name': 'Puzzle Numerico', 'visits': 0},
'03': {'name': 'Tutor IA', 'visits': 0},
'04': {'name': 'Quiz Challenge', 'visits': 0},
'05': {'name': 'Visualizador 3D', 'visits': 0},
'06': {'name': 'Code Playground', 'visits': 0},
'07': {'name': 'Physics Lab', 'visits': 0},
'08': {'name': 'Geo Explorer', 'visits': 0},
'09': {'name': 'Bio Simulator', 'visits': 0},
'10': {'name': 'Astro Quest', 'visits': 0}
}
if 'current_app' not in st.session_state:
st.session_state.current_app = '03'
CSS Global
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;700&display=swap');

.stApp {
background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f3460 100%);
}

.main-title {
font-family: 'Orbitron', sans-serif;
font-size: 3rem;
font-weight: 900;
text-align: center;
color: #00ffff;
text-shadow: 0 0 20px #00ffff, 0 0 40px #00ffff;
letter-spacing: 0.3em;
margin: 2rem 0;
animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
from { text-shadow: 0 0 10px #00ffff, 0 0 20px #00ffff; }
to { text-shadow: 0 0 30px #00ffff, 0 0 50px #00ffff, 0 0 70px #00ffff; }
}

.metrics-panel {
background: rgba(0, 255, 255, 0.05);
border: 2px solid rgba(0, 255, 255, 0.3);
border-radius: 15px;
padding: 1.5rem;
backdrop-filter: blur(10px);
box-shadow: 0 0 30px rgba(0, 255, 255, 0.2);
}

.metric-title {
font-family: 'Orbitron', sans-serif;
color: #00ffff;
text-align: center;
font-size: 1.5rem;
letter-spacing: 3px;
margin-bottom: 1rem;
text-shadow: 0 0 10px #00ffff;
}

.metric-item {
background: rgba(0, 255, 255, 0.05);
border-left: 3px solid #00ffff;
padding: 1rem;
margin-bottom: 0.8rem;
border-radius: 8px;
transition: all 0.3s ease;
}

.metric-item:hover {
background: rgba(0, 255, 255, 0.1);
transform: translateX(5px);
}

.metric-label {
color: #00ffff;
font-size: 0.85rem;
text-transform: uppercase;
letter-spacing: 1px;
font-family: 'Rajdhani', sans-serif;
}

.metric-value {
color: #fff;
font-size: 1.8rem;
font-weight: bold;
text-shadow: 0 0 10px #00ffff;
font-family: 'Orbitron', sans-serif;
}

.app-card {
background: linear-gradient(135deg, rgba(0, 255, 255, 0.1), rgba(0, 100, 255, 0.1));
border: 2px solid rgba(0, 255, 255, 0.3);
border-radius: 15px;
padding: 1.5rem;
text-align: center;
cursor: pointer;
transition: all 0.3s ease;
backdrop-filter: blur(10px);
box-shadow: 0 0 20px rgba(0, 255, 255, 0.2);
min-height: 140px;
display: flex;
flex-direction: column;
justify-content: center;
align-items: center;
}

.app-card:hover {
transform: translateY(-5px) scale(1.05);
box-shadow: 0 0 40px rgba(0, 255, 255, 0.5);
border-color: #00ffff;
}

.app-card.active {
background: linear-gradient(135deg, rgba(0, 255, 255, 0.3), rgba(0, 100, 255, 0.3));
border-color: #00ffff;
box-shadow: 0 0 50px rgba(0, 255, 255, 0.7);
}

.app-number {
font-family: 'Orbitron', sans-serif;
font-size: 2.5rem;
font-weight: 900;
color: #00ffff;
text-shadow: 0 0 20px #00ffff;
}

.app-name {
font-family: 'Rajdhani', sans-serif;
color: #fff;
font-size: 1rem;
margin-top: 0.5rem;
letter-spacing: 2px;
text-align: center;
}

.progress-bar {
width: 100%;
height: 8px;
background: rgba(0, 255, 255, 0.1);
border-radius: 4px;
overflow: hidden;
margin-top: 0.5rem;
}

.progress-fill {
height: 100%;
background: linear-gradient(90deg, #00ffff, #0080ff);
box-shadow: 0 0 10px #00ffff;
transition: width 0.5s ease;
}

div[data-testid="stButton"] > button {
background: rgba(0, 255, 255, 0.1);
border: 2px solid #00ffff;
color: #00ffff;
font-family: 'Orbitron', sans-serif;
letter-spacing: 2px;
transition: all 0.3s ease;
width: 100%;
}

div[data-testid="stButton"] > button:hover {
background: rgba(0, 255, 255, 0.3);
box-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
transform: translateY(-2px);
}

.footer {
text-align: center;
color: rgba(0, 255, 255, 0.6);
font-family: 'Rajdhani', sans-serif;
padding: 2rem;
letter-spacing: 2px;
}
</style>
""", unsafe_allow_html=True)
Titulo
st.markdown('<h1 class="main-title">PLATAFORMA EDUCATIVA IA</h1>', unsafe_allow_html=True)
Layout
col_carrusel, col_metrics = st.columns([2, 1])
with col_carrusel:
st.markdown("### 🎯 Selecciona una Aplicacion")
for row in range(2):
    cols = st.columns(5)
    for col_idx in range(5):
        app_num = f"{row * 5 + col_idx + 1:02d}"
        app_data = st.session_state.metrics[app_num]
        
        with cols[col_idx]:
            is_active = st.session_state.current_app == app_num
            card_class = "app-card active" if is_active else "app-card"
            
            st.markdown(f"""
            <div class="{card_class}">
                <div class="app-number">{app_num}</div>
                <div class="app-name">{app_data['name']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Abrir {app_num}", key=f"btn_{app_num}"):
                st.session_state.current_app = app_num
                st.session_state.metrics[app_num]['visits'] += 1
                st.rerun()
                with col_metrics:
st.markdown('<div class="metrics-panel">', unsafe_allow_html=True)
st.markdown('<h2 class="metric-title">📊 METRICAS</h2>', unsafe_allow_html=True)
with col_metrics:
st.markdown('<div class="metrics-panel">', unsafe_allow_html=True)
st.markdown('<h2 class="metric-title">📊 METRICAS</h2>', unsafe_allow_html=True)
st.markdown("---")
st.markdown(f"### 🎮 {st.session_state.metrics[st.session_state.current_app]['name']}")
current_app = st.session_state.current_app
try:
if current_app == '01':
from apps.math_quest import render_app
render_app()
elif current_app == '02':
from apps.puzzle_numerico import render_app
render_app()
elif current_app == '03':
from apps.tutor_ia import render_app
render_app()
elif current_app == '04':
from apps.quiz_challenge import render_app
render_app()
elif current_app == '05':
from apps.visualizador_3d import render_app
render_app()
elif current_app == '06':
from apps.code_playground import render_app
render_app()
elif current_app == '07':
from apps.physics_lab import render_app
render_app()
elif current_app == '08':
from apps.geo_explorer import render_app
render_app()
elif current_app == '09':
from apps.bio_simulator import render_app
render_app()
elif current_app == '10':
from apps.astro_quest import render_app
render_app()
except ImportError as e:
st.warning(f"⚠️ Aplicacion en construccion")
st.info(f"Error: {e}")
st.markdown("""
<div class="footer">
🎓 PLATAFORMA EDUCATIVA IA | MEDELLIN, COLOMBIA | 2026
</div>
""", unsafe_allow_html=True)
</content>
</write_to_file>
