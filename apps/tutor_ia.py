<write_to_file>
<path>apps/tutor_ia.py</path>
<content>"""
Tutor IA - Asistente Inteligente Educativo
Aplicacion 03 del carrusel
"""
import streamlit as st
import random

def render_app():
st.markdown("""
<style>
.tutor-container {
background: linear-gradient(135deg, rgba(0, 255, 255, 0.05), rgba(138, 43, 226, 0.05));
border: 2px solid rgba(0, 255, 255, 0.3);
border-radius: 20px;
padding: 2rem;
backdrop-filter: blur(10px);
box-shadow: 0 0 40px rgba(0, 255, 255, 0.2);
}
    .tutor-avatar {
        width: 120px;
        height: 120px;
        margin: 0 auto 1rem;
        background: linear-gradient(135deg, #00ffff, #8a2be2);
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 4rem;
        box-shadow: 0 0 40px rgba(0, 255, 255, 0.6);
        animation: pulse-avatar 2s ease-in-out infinite;
    }
    
    @keyframes pulse-avatar {
        0%, 100% { transform: scale(1); box-shadow: 0 0 40px rgba(0, 255, 255, 0.6); }
        50% { transform: scale(1.05); box-shadow: 0 0 60px rgba(0, 255, 255, 0.8); }
    }
    
    .tutor-name {
        font-family: 'Orbitron', sans-serif;
        text-align: center;
        color: #00ffff;
        font-size: 2rem;
        letter-spacing: 3px;
        text-shadow: 0 0 20px #00ffff;
        margin-bottom: 1rem;
    }
    
    .chat-message {
        padding: 1rem 1.5rem;
        margin: 0.8rem 0;
        border-radius: 15px;
        animation: slideIn 0.5s ease;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .user-message {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.2), rgba(0, 100, 255, 0.2));
        border: 2px solid rgba(0, 255, 255, 0.5);
        margin-left: 2rem;
        color: #fff;
    }
    
    .tutor-message {
        background: linear-gradient(135deg, rgba(138, 43, 226, 0.2), rgba(0, 255, 255, 0.1));
        border: 2px solid rgba(138, 43, 226, 0.5);
        margin-right: 2rem;
        color: #fff;
    }
    
    .achievement-badge {
        background: linear-gradient(135deg, #ffd700, #ff8c00);
        border-radius: 50%;
        width: 60px;
        height: 60px;
        display: inline-flex;
        justify-content: center;
        align-items: center;
        font-size: 2rem;
        margin: 0.5rem;
        box-shadow: 0 0 20px rgba(255, 215, 0, 0.6);
    }
</style>
""", unsafe_allow_html=True)

if 'tutor_chat' not in st.session_state:
    st.session_state.tutor_chat = []
if 'tutor_achievements' not in st.session_state:
    st.session_state.tutor_achievements = []
if 'tutor_topics_explored' not in st.session_state:
    st.session_state.tutor_topics_explored = set()

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="tutor-container">', unsafe_allow_html=True)
    st.markdown("""
    <div class="tutor-avatar">🧠</div>
    <div class="tutor-name">TUTOR IA</div>
    """, unsafe_allow_html=True)
    
    if len(st.session_state.tutor_chat) == 0:
        st.markdown("""
        <div class="chat-message tutor-message">
            <strong>¡Hola! Soy tu Tutor IA. Puedo ayudarte con:</strong><br><br>
            📐 <strong>Matematicas</strong> - Desde sumas hasta algebra<br>
            🔬 <strong>Ciencia</strong> - Fisica, biologia, astronomia<br>
            💻 <strong>Programacion</strong> - Conceptos basicos<br>
            📚 <strong>Historia</strong> - Eventos importantes<br><br>
            ¿Sobre que tema quieres aprender hoy?
        </div>
        """, unsafe_allow_html=True)
    
    for msg in st.session_state.tutor_chat:
        if msg['role'] == 'user':
            st.markdown(f'<div class="chat-message user-message"><strong>Tu:</strong> {msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-message tutor-message"><strong>🧠 Tutor IA:</strong> {msg["content"]}</div>', unsafe_allow_html=True)
    
    user_input = st.text_input("💬 Escribe tu pregunta:", key="tutor_input", placeholder="Ej: ¿Que es la gravedad?")
    
    col_btn1, col_btn2, col_btn3 = st.columns(3)
    with col_btn1:
        if st.button("🚀 Preguntar", use_container_width=True):
            if user_input.strip():
                process_question(user_input)
                st.rerun()
    
    with col_btn2:
        if st.button("🔄 Nueva Conversacion", use_container_width=True):
            st.session_state.tutor_chat = []
            st.rerun()
    
    with col_btn3:
        if st.button("🎲 Tema Aleatorio", use_container_width=True):
            suggest_random_topic()
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown("### 🎯 Temas Populares")
    
    topics = [
        ("📐 Suma", "suma"),
        ("📐 Algebra", "algebra"),
        ("🔬 Gravedad", "gravedad"),
        ("🌱 Fotosintesis", "fotosintesis"),
        ("💻 Variables", "variables"),
        ("🏛️ Egipto", "antiguo_egipto"),
        ("🇨🇴 Colombia", "colombia"),
        ("🔌 Electricidad", "electricidad")
    ]
    
    for topic_name, topic_key in topics:
        if st.button(topic_name, key=f"topic_{topic_key}", use_container_width=True):
            process_topic(topic_key)
            st.rerun()
    
    st.markdown("### 🏆 Logros")
    if len(st.session_state.tutor_achievements) == 0:
        st.info("💡 Haz preguntas para desbloquear logros")
    else:
        achievement_html = ""
        for achievement in st.session_state.tutor_achievements:
            achievement_html += f'<div class="achievement-badge">{achievement}</div>'
        st.markdown(achievement_html, unsafe_allow_html=True)
    
    st.markdown("### 📊 Tu Progreso")
    st.metric("Temas Explorados", len(st.session_state.tutor_topics_explored))
    st.metric("Preguntas", len([m for m in st.session_state.tutor_chat if m['role'] == 'user']))
  def process_question(question):
question_lower = question.lower()
st.session_state.tutor_chat.append({
    'role': 'user',
    'content': question
})

knowledge_base = {
    'matematicas': {
        'temas': {
            'suma': ['suma', 'sumar', 'agregar', 'juntar', '+'],
            'resta': ['resta', 'restar', 'quitar', '-', 'diferencia'],
            'multiplicacion': ['multiplicacion', 'multiplicar', 'veces', '×', '*'],
            'division': ['division', 'dividir', 'repartir', '÷', '/'],
            'fracciones': ['fraccion', 'fracciones', 'medio', 'tercio', 'parte'],
            'algebra': ['algebra', 'algebraica', 'ecuacion', 'incognita', 'x'],
            'geometria': ['geometria', 'triangulo', 'circulo', 'cuadrado', 'forma']
        }
    },
    'ciencia': {
        'temas': {
            'gravedad': ['gravedad', 'caer', 'peso', 'newton', 'atraccion'],
            'fotosintesis': ['fotosintesis', 'planta', 'hoja', 'clorofila', 'oxigeno'],
            'celula': ['celula', 'celulas', 'microscopio', 'biologia', 'organismo'],
            'sistema_solar': ['sistema solar', 'planeta', 'sol', 'luna', 'tierra', 'marte'],
            'electricidad': ['electricidad', 'electron', 'corriente', 'voltio', 'amperio']
        }
    },
    'programacion': {
        'temas': {
            'variables': ['variable', 'variables', 'guardar', 'dato', 'valor'],
            'funciones': ['funcion', 'funciones', 'reutilizar', 'receta', 'bloque'],
            'bucles': ['bucle', 'bucles', 'repetir', 'loop', 'for', 'while'],
            'condicionales': ['condicional', 'if', 'si', 'decision', 'condicion'],
            'algoritmos': ['algoritmo', 'algoritmos', 'pasos', 'proceso', 'secuencia']
        }
    },
    'historia': {
        'temas': {
            'colombia': ['colombia', 'colombiano', 'independencia', 'bolivar', 'muisca'],
            'antiguo_egipto': ['egipto', 'faraon', 'piramide', 'nilo', 'momia'],
            'revolucion_francesa': ['revolucion francesa', 'francia', '1789', 'libertad']
        }
    }
}

detailed_knowledge = {
    'suma': 'La suma es combinar dos o mas cantidades. Ejemplo: 5 + 3 = 8. 💡 Tip: La suma es conmutativa, 5+3 = 3+5.',
    'resta': 'La resta es encontrar la diferencia. Ejemplo: 10 - 4 = 6. 💡 Tip: La resta no es conmutativa.',
    'multiplicacion': 'La multiplicacion es suma repetida. 4 × 3 = 4+4+4 = 12. 💡 Tip: Aprende las tablas.',
    'division': 'La division es repartir en partes iguales. 12 ÷ 3 = 4. 💡 Tip: Es la inversa de la multiplicacion.',
    'fracciones': 'Una fraccion es parte de un todo. 1/2 = una de dos partes. 💡 Ejemplo: 3/4 = 3 partes de 4.',
    'algebra': 'El algebra usa letras para numeros desconocidos. Si x + 5 = 10, entonces x = 5. 💡 Ejemplo: 2x + 3 = 11 → x = 4',
    'geometria': 'La geometria estudia formas. Triangulo=3 lados, cuadrado=4 lados iguales. 💡 Dato: Angulos internos triangulo = 180°',
    'gravedad': 'Gravedad atrae objetos con masa. En Tierra: 9.8 m/s². 💡 Dato: En la Luna es 6 veces menor.',
    'fotosintesis': 'Plantas convierten luz, agua y CO2 en glucosa y oxigeno. 💡 Formula: 6CO2 + 6H2O + luz → C6H12O6 + 6O2',
    'celula': 'Unidad basica de la vida. Nucleo= cerebro, mitocondrias=energia. 💡 Dato: Cuerpo humano = 37 billones de celulas.',
    'sistema_solar': '8 planetas orbitando el Sol. 💡 Dato: Jupiter es tan grande que cabrian 1300 Tierras.',
    'electricidad': 'Flujo de electrones. 💡 Formula: V = I × R (Voltaje = Corriente × Resistencia)',
    'variables': 'Caja con etiqueta para guardar info. Ejemplo: edad = 15. 💡 Python: nombre = "Ana"',
    'funciones': 'Bloque de codigo reutilizable. 💡 Ejemplo: def saludar(nombre): return "Hola " + nombre',
    'bucles': 'Repiten instrucciones. 💡 Ejemplo: for i in range(3): print("Iteracion", i)',
    'condicionales': 'Toman decisiones. 💡 Ejemplo: if nota >= 6: print("Aprobado") else: print("Reprobado")',
    'algoritmos': 'Secuencia de pasos para resolver un problema. Como una receta de cocina.',
    'colombia': 'Habitaron Muiscas, Tayronas, Quimbayas. Independencia en 1819 con Bolivar. 💡 Dato: 2do pais mas biodiverso.',
    'antiguo_egipto': '3000 años. Piramides, jeroglificos, momificacion. 💡 Dato: Gran Piramide tardo 20 años.',
    'revolucion_francesa': '1789. "Libertad, Igualdad, Fraternidad". 💡 Dato: 14 de julio es dia nacional de Francia.'
}

topic_found = None
for category, data in knowledge_base.items():
    for topic, keywords in data['temas'].items():
        for keyword in keywords:
            if keyword in question_lower:
                topic_found = topic
                break
        if topic_found:
            break
    if topic_found:
        break

if topic_found:
    response = detailed_knowledge.get(topic_found, 'Tema encontrado.')
    st.session_state.tutor_topics_explored.add(topic_found)
    check_achievements()
else:
    responses = [
        "Interesante pregunta. ¿Podrias darme mas detalles? Puedo ayudarte con matematicas, ciencia, programacion o historia.",
        "¡Buena pregunta! Especifica si te refieres a matematicas, ciencias, programacion o historia.",
        "Me encanta tu curiosidad. Puedo explicar: suma, resta, gravedad, celulas, programacion, historia. ¿Cual teintriga?"
    ]
    response = random.choice(responses)

st.session_state.tutor_chat.append({
    'role': 'tutor',
    'content': response
})
def process_topic(topic_key):
topic_names = {
'suma': '¿Que es la suma?',
'algebra': '¿Que es el algebra?',
'gravedad': '¿Que es la gravedad?',
'fotosintesis': '¿Que es la fotosintesis?',
'variables': '¿Que son las variables?',
'antiguo_egipto': 'Cuentame del Antiguo Egipto',
'colombia': 'Cuentame de Colombia',
'electricidad': '¿Que es la electricidad?'
}
question = topic_names.get(topic_key, f"Explicame sobre {topic_key}")
process_question(question)
def suggest_random_topic():
topics = [
"¿Que es la gravedad?",
"Explicame las fracciones",
"¿Como funciona la fotosintesis?",
"¿Que son las variables?",
"Cuentame del Antiguo Egipto",
"¿Que es un algoritmo?",
"Explicame la division"
]
suggestion = random.choice(topics)
st.session_state.tutor_chat.append({
'role': 'tutor',
'content': f"💡 <strong>Sugerencia:</strong> ¿Que tal si preguntas sobre... {suggestion}"
})
def check_achievements():
achievements = {1: '🌟', 3: '🔥', 5: '🏆', 10: '💎', 15: '👑'}
topics_count = len(st.session_state.tutor_topics_explored)
for threshold, badge in achievements.items():
if topics_count >= threshold and badge not in st.session_state.tutor_achievements:
st.session_state.tutor_achievements.append(badge)
</content>
</write_to_file>
