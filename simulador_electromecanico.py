import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from datetime import datetime

# ==========================================
# CONFIGURACIÓN DE PÁGINA
# ==========================================
st.set_page_config(page_title="HMI Electromecánico", page_icon="⚙️", layout="wide")

# ==========================================
# 1. MOTOR GRÁFICO DEL SCADA ANIMADO (SVG)
# ==========================================
def render_scada_svg(v, r, i, p, breaker, circuit_type, rpm_in, ratio, rpm_out, gear_type, mech_engaged, fault_elec, fault_mech):
    
    # Colores Dinámicos
    c_on = "#39A900"
    c_off = "#95A5A6"
    c_err = "#E74C3C"
    c_warn = "#F1C40F"
    
    c_breaker = c_on if breaker else c_err
    if fault_elec: c_breaker = c_err
    
    # Animaciones
    anim_belt = f"move_belt {max(0.1, 2.0 - (rpm_in/1000.0))}s linear infinite" if (breaker and mech_engaged and not fault_elec and not fault_mech and rpm_in > 0) else "none"
    anim_gear = f"spin {max(0.5, 300.0/max(1, rpm_out))}s linear infinite" if anim_belt != "none" else "none"
    
    svg = f"""
    <style>
        @keyframes move_belt {{ 100% {{ stroke-dashoffset: -40; }} }}
        @keyframes spin {{ 100% {{ transform: rotate(360deg); }} }}
        .scada-txt {{ font-family: Arial, sans-serif; font-size: 12px; font-weight: bold; fill: #333; }}
        .scada-val {{ font-family: 'Courier New', monospace; font-size: 16px; font-weight: bold; fill: #00324D; }}
        .scada-title {{ font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #FFF; }}
    </style>
    <svg viewBox="0 0 1000 500" width="100%" height="100%" style="background-color: #F8F9FA; border: 3px solid #7F8C8D; border-radius: 8px;">
        <rect x="0" y="0" width="1000" height="40" fill="#00324D"/>
        <text x="20" y="25" class="scada-title">HMI BANCO DE PRUEBAS ELECTROMECÁNICO</text>
        <circle cx="950" cy="20" r="10" fill="{c_on if breaker else c_off}"/>
        <text x="880" y="25" class="scada-title">POWER</text>

        <rect x="20" y="60" width="350" height="420" fill="#ECF0F1" stroke="#BDC3C7" stroke-width="4" rx="10"/>
        <text x="40" y="90" class="scada-txt">MÓDULO ELÉCTRICO (LEY DE OHM & KIRCHHOFF)</text>
        
        <path d="M 80,150 L 250,150 L 250,300 L 80,300 Z" stroke="#34495E" stroke-width="4" fill="none"/>
        <circle cx="80" cy="225" r="30" fill="#FFF" stroke="#E74C3C" stroke-width="4"/>
        <text x="65" y="230" class="scada-txt">V_in</text>
        
        <rect x="230" y="200" width="40" height="50" fill="#F39C12" stroke="#333" stroke-width="2"/>
        <text x="240" y="230" class="scada-txt">R1</text>
        
        <rect x="40" y="340" width="120" height="60" fill="#FFF" stroke="#333" stroke-width="2"/>
        <text x="50" y="360" class="scada-txt">Tensión (V)</text>
        <text x="50" y="385" class="scada-val" fill="{'#E74C3C' if fault_elec else '#00324D'}">{v:.1f} V</text>
        
        <rect x="180" y="340" width="150" height="60" fill="#FFF" stroke="#333" stroke-width="2"/>
        <text x="190" y="360" class="scada-txt">Corriente (A)</text>
        <text x="190" y="385" class="scada-val">{i:.2f} A</text>

        <rect x="40" y="410" width="290" height="50" fill="#2C3E50" stroke="#333"/>
        <text x="50" y="430" class="scada-txt" fill="#FFF">Potencia Consumida: {p:.1f} W | Tipo: {circuit_type}</text>

        <rect x="390" y="60" width="590" height="420" fill="#ECF0F1" stroke="#BDC3C7" stroke-width="4" rx="10"/>
        <text x="410" y="90" class="scada-txt">MÓDULO MECÁNICO (TRANSMISIÓN & POTENCIA)</text>

        <rect x="420" y="150" width="100" height="80" fill="{c_on if (breaker and not fault_elec) else c_off}" stroke="#333" stroke-width="3" rx="10"/>
        <text x="440" y="195" class="scada-title">MOTOR</text>
        
        <circle cx="560" cy="190" r="30" fill="#7F8C8D" stroke="#333" stroke-width="4"/> <circle cx="750" cy="190" r="{30 * ratio}" fill="#7F8C8D" stroke="#333" stroke-width="4"/> <path d="M 560,{160} L 750,{190 - (30*ratio)}" stroke="#2C3E50" stroke-width="6" stroke-dasharray="15,10" style="animation: {anim_belt};" fill="none"/>
        <path d="M 560,{220} L 750,{190 + (30*ratio)}" stroke="#2C3E50" stroke-width="6" stroke-dasharray="15,10" style="animation: {anim_belt};" fill="none"/>

        <rect x="830" y="140" width="120" height="100" fill="#95A5A6" stroke="#333" stroke-width="4"/>
        <text x="840" y="160" class="scada-txt" fill="#FFF">GEARBOX</text>
        <text x="840" y="180" class="scada-txt" fill="#FFF">{gear_type}</text>
        
        <g style="transform-box: fill-box; transform-origin: center; animation: {anim_gear};">
            <circle cx="890" cy="210" r="20" fill="#F39C12" stroke="#333" stroke-width="2" stroke-dasharray="5,5"/>
        </g>

        <rect x="750" y="320" width="200" height="40" fill="#BDC3C7" stroke="#333" stroke-width="2"/>
        <path d="M 750,330 L 950,330 M 750,340 L 950,340 M 750,350 L 950,350" stroke="#7F8C8D" stroke-width="2"/>
        <rect x="820" y="310" width="40" height="60" fill="#3498DB" stroke="#333" stroke-width="2"/>
        <text x="815" y="390" class="scada-txt">Husillo Rosca Cuadrada</text>

        <rect x="420" y="320" width="140" height="60" fill="#FFF" stroke="#333" stroke-width="2"/>
        <text x="430" y="340" class="scada-txt">Entrada (RPM)</text>
        <text x="430" y="365" class="scada-val">{rpm_in} RPM</text>

        <rect x="580" y="320" width="140" height="60" fill="#FFF" stroke="#333" stroke-width="2"/>
        <text x="590" y="340" class="scada-txt">Salida (RPM)</text>
        <text x="590" y="365" class="scada-val">{rpm_out:.1f} RPM</text>

    </svg>
    """
    return svg

# ==========================================
# 2. ESTILOS Y MEMORIA
# ==========================================
st.markdown("""
<style>
    .stApp { background-color: #FFFFFF; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; } 
    .mision-box { background-color: #F0F3F4; border-left: 6px solid #2980B9; padding: 20px; border-radius: 5px; margin-bottom: 20px;} 
    section[data-testid="stSidebar"] { background-color: #2C3E50 !important; } 
    section[data-testid="stSidebar"] * { color: #ECF0F1 !important; } 
    .stSlider { margin-bottom: -10px; }
</style>
""", unsafe_allow_html=True)

# Inicialización de variables en Session State
if 'setup_done' not in st.session_state: st.session_state.setup_done = False
if 'nombre' not in st.session_state: st.session_state.nombre = ""
if 'lang' not in st.session_state: st.session_state.lang = "es"
if 'start_time' not in st.session_state: st.session_state.start_time = None
if 'idx' not in st.session_state: st.session_state.idx = 0
if 'score' not in st.session_state: st.session_state.score = 0

# MÉTRICAS ESTRICTAS
if 'fallos_teoria' not in st.session_state: st.session_state.fallos_teoria = 0
if 'fallos_scada' not in st.session_state: st.session_state.fallos_scada = 0
if 'errores_seguridad' not in st.session_state: st.session_state.errores_seguridad = 0

# Variables del Proceso
if 'vars' not in st.session_state:
    st.session_state.vars = {
        'breaker': False, 'v_sp': 0.0, 'r_sp': 100.0, 'circuit': "Serie",
        'rpm_motor': 0, 'pulley_ratio': 1.0, 'gear_type': "Rectos / Spur", 'mech_engaged': False
    }

if 'faults' not in st.session_state:
    st.session_state.faults = {'falla_elec': False, 'falla_mech': False}

# ==========================================
# 3. PANTALLA DE REGISTRO
# ==========================================
if not st.session_state.setup_done:
    st.markdown("<h1 style='color:#2980B9; text-align:center;'>⚙️ HMI Electromecánica Industrial</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Validación de Sistemas Eléctricos y Transmisión Mecánica</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        name = st.text_input("Nombre del Aprendiz / Learner Name:")
        lang_sel = st.radio("Idioma del Entorno / Environment Language:", ["Español", "English (Industrial Standard)"])
        
        if st.button("INICIAR SIMULACIÓN / START", type="primary", use_container_width=True) and name:
            st.session_state.setup_done = True
            st.session_state.nombre = name
            st.session_state.lang = "es" if "Español" in lang_sel else "en"
            st.session_state.start_time = datetime.now()
            st.rerun()
    st.stop()

# ==========================================
# 4. PANEL LATERAL (CONTROLES HMI)
# ==========================================
is_es = st.session_state.lang == "es"
elapsed = datetime.now() - st.session_state.start_time
mins, secs = divmod(elapsed.seconds, 60)

st.sidebar.success(f"👨‍🔧 {'Técnico' if is_es else 'Technician'}: {st.session_state.nombre}")
st.sidebar.markdown(f"<h3 style='text-align: center; color: #E74C3C;'>⏱️ {mins:02d}:{secs:02d}</h3>", unsafe_allow_html=True)
st.sidebar.markdown("---")

st.sidebar.markdown(f"### ⚡ {'CONTROL ELÉCTRICO' if is_es else 'ELECTRICAL CONTROL'}")
st.session_state.vars['breaker'] = st.sidebar.toggle("Main Breaker (LOTO)", value=st.session_state.vars['breaker'])
st.session_state.vars['v_sp'] = st.sidebar.slider("Voltaje / Voltage (V)", 0.0, 240.0, st.session_state.vars['v_sp'], 10.0)
st.session_state.vars['r_sp'] = st.sidebar.slider("Resistencia / Resistance (Ω)", 10.0, 500.0, st.session_state.vars['r_sp'], 10.0)
st.session_state.vars['circuit'] = st.sidebar.radio("Tipo de Circuito / Circuit Type", ["Serie / Series", "Paralelo / Parallel"], index=0 if "Serie" in st.session_state.vars['circuit'] else 1)

st.sidebar.markdown("---")
st.sidebar.markdown(f"### ⚙️ {'CONTROL MECÁNICO' if is_es else 'MECHANICAL CONTROL'}")
st.session_state.vars['mech_engaged'] = st.sidebar.toggle("Embrague / Clutch", value=st.session_state.vars['mech_engaged'])
st.session_state.vars['rpm_motor'] = st.sidebar.slider("Motor RPM", 0, 3600, st.session_state.vars['rpm_motor'], 100)
st.session_state.vars['pulley_ratio'] = st.sidebar.select_slider("Relación Poleas / Pulley Ratio (D2/D1)", options=[0.5, 1.0, 2.0, 3.0], value=st.session_state.vars['pulley_ratio'])
st.session_state.vars['gear_type'] = st.sidebar.selectbox("Tipo Engranaje / Gear Type", ["Rectos / Spur", "Helicoidales / Helical", "Cónicos / Bevel", "Sinfín-Corona / Worm Gear"])

if st.sidebar.button("🛠️ Reset Fallas / Reset Faults"):
    st.session_state.faults['falla_elec'] = False
    st.session_state.faults['falla_mech'] = False

# ==========================================
# 5. LÓGICA FÍSICA Y MATEMÁTICA
# ==========================================
v = st.session_state.vars
f = st.session_state.faults

# Cálculos Eléctricos (Ley de Ohm y Potencia)
if v['breaker'] and not f['falla_elec']:
    current_i = v['v_sp'] / v['r_sp'] if v['r_sp'] > 0 else 0
    # Si es paralelo y bajamos resistencia simulamos aumento de corriente
    if "Paralelo" in v['circuit']: current_i *= 2 
    power_p = v['v_sp'] * current_i
    
    # Falla por sobrecorriente (>10A)
    if current_i > 15.0:
        f['falla_elec'] = True
        st.session_state.errores_seguridad += 1
        st.toast("⚠️ SOBRECORRIENTE: Breaker disparado / OVERCURRENT: Breaker tripped", icon="🔥")
else:
    current_i = 0.0
    power_p = 0.0

# Cálculos Mecánicos (Transmisión)
if v['breaker'] and v['mech_engaged'] and not f['falla_elec'] and not f['falla_mech']:
    # Relación de transmisión: RPM_out = RPM_in / Relacion
    rpm_intermedio = v['rpm_motor'] / v['pulley_ratio']
    
    gear_reductions = {
        "Rectos / Spur": 2.0,
        "Helicoidales / Helical": 3.0,
        "Cónicos / Bevel": 1.0,
        "Sinfín-Corona / Worm Gear": 40.0
    }
    reduction = gear_reductions[v['gear_type']]
    rpm_out = rpm_intermedio / reduction
else:
    rpm_out = 0.0

# ==========================================
# 6. RENDERIZADO PRINCIPAL
# ==========================================
components.html(render_scada_svg(
    v=v['v_sp'] if v['breaker'] else 0.0, r=v['r_sp'], i=current_i, p=power_p, 
    breaker=v['breaker'], circuit_type=v['circuit'], rpm_in=v['rpm_motor'], 
    ratio=v['pulley_ratio'], rpm_out=rpm_out, gear_type=v['gear_type'], 
    mech_engaged=v['mech_engaged'], fault_elec=f['falla_elec'], fault_mech=f['falla_mech']
), height=520)

# ==========================================
# 7. MISIONES GAMIFICADAS (GAMIFICATION)
# ==========================================
MISIONES = [
    {
        "id": "M1", 
        "q": "¿Cuál es la unidad básica en el Sistema Internacional (SI) para medir la Corriente Eléctrica?" if is_es else "What is the SI unit for Electrical Current?", 
        "ans": ["a) Voltio / Volt (V)", "b) Amperio / Ampere (A)", "c) Ohmio / Ohm (Ω)"], "c": "b", 
        "req": lambda: v['breaker'] == True,
        "req_msg": "Enciende el Breaker Principal / Turn on Main Breaker."
    },
    {
        "id": "M2", 
        "q": "Según la Ley de Ohm, si tienes 120V y necesitas 2.0A exactos, ¿qué resistencia (Ω) debes configurar?" if is_es else "By Ohm's Law, for 120V and 2.0A, what resistance is needed?", 
        "ans": ["a) 120 Ω", "b) 60 Ω", "c) 240 Ω"], "c": "b", 
        "req": lambda: v['v_sp'] == 120 and v['r_sp'] == 60 and current_i == 2.0,
        "req_msg": "Ajusta V=120V y R=60Ω en el panel / Set V=120V and R=60Ω."
    },
    {
        "id": "M3", 
        "q": "En un circuito donde la caída de voltaje es la misma para todos los componentes, estamos hablando de un circuito en:" if is_es else "A circuit where voltage drop is the same across all components is:", 
        "ans": ["a) Serie / Series", "b) Paralelo / Parallel", "c) Mixto / Mixed"], "c": "b", 
        "req": lambda: "Paralelo" in v['circuit'],
        "req_msg": "Cambia el selector a Paralelo / Switch to Parallel."
    },
    {
        "id": "M4", 
        "q": "¿Cuál es la fórmula para calcular la Potencia Eléctrica?" if is_es else "What is the formula for Electrical Power?", 
        "ans": ["a) P = V * I", "b) P = V / R", "c) P = I / V"], "c": "a", 
        "req": lambda: power_p >= 400,
        "req_msg": "Aumenta el voltaje hasta consumir más de 400 W / Increase voltage to consume >400 W."
    },
    {
        "id": "M5", 
        "q": "¿Qué instrumento usarías para medir la tensión (V) de manera segura?" if is_es else "What instrument safely measures voltage?", 
        "ans": ["a) Osciloscopio / Oscilloscope", "b) Multímetro en paralelo / Multimeter in parallel", "c) Amperímetro en serie / Ammeter in series"], "c": "b", 
        "req": lambda: v['mech_engaged'] == True,
        "req_msg": "Activa el Embrague Mecánico / Engage the Mechanical Clutch."
    },
    {
        "id": "M6", 
        "q": "Si la polea conducida es del doble de diámetro que la motriz (D2/D1 = 2.0), la velocidad de salida será:" if is_es else "If driven pulley is twice the drive pulley (ratio=2.0), output speed is:", 
        "ans": ["a) El doble / Double", "b) La mitad / Half", "c) Igual / Same"], "c": "b", 
        "req": lambda: v['pulley_ratio'] == 2.0 and v['rpm_motor'] > 1000,
        "req_msg": "Ajusta Ratio=2.0 y RPM > 1000 / Set Ratio=2.0 and RPM > 1000."
    },
    {
        "id": "M7", 
        "q": "¿Qué tipo de engranaje se utiliza para transmitir potencia entre ejes paralelos, reduciendo el ruido y soportando mayores cargas?" if is_es else "Which gear transmits power on parallel shafts, reducing noise and handling higher loads?", 
        "ans": ["a) Rectos / Spur", "b) Helicoidales / Helical", "c) Cónicos / Bevel"], "c": "b", 
        "req": lambda: "Helicoidales" in v['gear_type'],
        "req_msg": "Selecciona Engranajes Helicoidales / Select Helical Gears."
    },
    {
        "id": "M8", 
        "q": "Para lograr una altísima reducción de velocidad (ej. 40:1) y que el sistema sea irreversible (no retroceda), usas:" if is_es else "For high reduction (40:1) and irreversible motion, use:", 
        "ans": ["a) Cónicos / Bevel", "b) Sinfín-Corona / Worm Gear", "c) Cadenas / Chains"], "c": "b", 
        "req": lambda: "Sinfín" in v['gear_type'],
        "req_msg": "Selecciona Sinfín-Corona / Select Worm Gear."
    },
    {
        "id": "M9", 
        "q": "El actuador lineal final utiliza una rosca cuadrada. ¿Cuál es su ventaja principal frente a una rosca triangular?" if is_es else "The linear actuator uses a square thread. What is its main advantage?", 
        "ans": ["a) Mejor sujeción / Better fastening", "b) Transmisión eficiente de potencia motriz / Efficient power transmission", "c) Es más económica / Cheaper"], "c": "b", 
        "req": lambda: rpm_out > 0 and rpm_out < 100,
        "req_msg": "Ajusta el sistema para que la salida final (RPM) sea mayor a 0 pero menor a 100 / Adjust system so RPM_out is between 0 and 100."
    },
    {
        "id": "M10", 
        "q": "Norma LOTO (Lockout/Tagout): Para intervenir mecánicamente el equipo de forma segura, debes:" if is_es else "LOTO Standard: To safely perform mechanical maintenance, you must:", 
        "ans": ["a) Solo detener el motor / Only stop motor", "b) Desenergizar bajando el Breaker / De-energize by tripping Breaker", "c) Desconectar la correa / Disconnect belt"], "c": "b", 
        "req": lambda: v['breaker'] == False and v['rpm_motor'] == 0,
        "req_msg": "Baja el Breaker y pon RPM en 0 / Trip Breaker and set RPM to 0."
    }
]

if st.session_state.idx < len(MISIONES):
    m = MISIONES[st.session_state.idx]
    st.markdown(f"<div class='mision-box'><b>{'Misión' if is_es else 'Mission'} {st.session_state.idx + 1}/10:</b><br>{m['q']}</div>", unsafe_allow_html=True)
    
    ans = st.radio("Teoría / Theory:", m['ans'], key=f"rad_{m['id']}")
    
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🔎 Validar Teoría / Validate Theory", use_container_width=True):
            if ans.startswith(m['c']): 
                st.success("✅ OK. Ahora aplica la Acción HMI / Now apply HMI Action.")
            else: 
                st.session_state.fallos_teoria += 1
                st.error(f"❌ Error. Fallos acumulados: {st.session_state.fallos_teoria}")
    with col_b:
        if st.button("🚀 Ejecutar y Validar HMI / Validate HMI", type="primary", use_container_width=True):
            if ans.startswith(m['c']):
                if m['req']():
                    st.session_state.idx += 1
                    st.session_state.score += 10
                    st.success("✅ ¡Misión superada! / Mission Passed!")
                    st.rerun()
                else:
                    st.session_state.fallos_scada += 1
                    st.error(f"❌ HMI Incorrecto: {m['req_msg']} (Fallos: {st.session_state.fallos_scada})")
            else:
                st.warning("⚠️ Primero responde correctamente la teoría / Answer theory correctly first.")
else:
    # PANTALLA FINAL Y EXPORTACIÓN OEE / MÉTRICAS
    penalizacion = (st.session_state.fallos_teoria * 2) + (st.session_state.fallos_scada * 3) + (st.session_state.errores_seguridad * 10)
    final_score = max(0, st.session_state.score - penalizacion)
    
    st.success(f"🏆 ¡Pruebas Finalizadas! / Testing Complete! Puntaje: {final_score}/100")
    
    st.info(f"""
    📊 **Reporte de Desempeño / Performance Report:**
    * Tiempo Total: {mins}m {secs}s
    * Fallos Teóricos: {st.session_state.fallos_teoria} (Penalización: -2 pts c/u)
    * Fallos Operativos SCADA: {st.session_state.fallos_scada} (Penalización: -3 pts c/u)
    * Errores Críticos (Seguridad/Corto): {st.session_state.errores_seguridad} (Penalización: -10 pts c/u)
    """)

    df = pd.DataFrame([{
        "Aprendiz": st.session_state.nombre, 
        "Idioma": st.session_state.lang,
        "Puntaje_Final": final_score, 
        "Tiempo_Resolucion_Segundos": elapsed.seconds,
        "Fallos_Teoricos": st.session_state.fallos_teoria,
        "Fallos_SCADA": st.session_state.fallos_scada,
        "Errores_Seguridad_LOTO": st.session_state.errores_seguridad,
        "Fecha_Evaluacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }])
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Descargar Reporte CSV (Power BI) / Download CSV", csv, f"Reporte_ElectroMech_{st.session_state.nombre}.csv", "text/csv")