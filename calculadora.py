import streamlit as st

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Dosis Pediátrica Segura",
    page_icon="💉",
    layout="centered"
)

# --- ESTILOS CSS (Opcional para que se vea mejor) ---
st.markdown("""
    <style>
    .big-font { font-size:24px !important; font-weight: bold; color: #2E86C1; }
    .warning { background-color: #ffcccc; padding: 10px; border-radius: 5px; border: 1px solid #ff0000; }
    </style>
    """, unsafe_allow_html=True)

# --- TÍTULO Y ADVERTENCIA ---
st.title("👶 Calculadora de Dosis Pediátrica")
st.markdown("---")

st.error("⚠️ **ADVERTENCIA MÉDICA:** Esta herramienta es solo una ayuda matemática. Nunca administres medicamentos sin la indicación expresa de un médico. Las dosis varían según la patología.")

# --- BARRA LATERAL (Entradas rápidas) ---
with st.sidebar:
    st.header("⚙️ Configuración Rápida")
    tipo_med = st.selectbox(
        "Selecciona un medicamento común (Referencia):",
        ("Manual (Personalizado)", "Ibuprofeno 2% (20mg/ml)", "Ibuprofeno 4% (40mg/ml)", "Paracetamol (100mg/ml)", "Amoxicilina 500 (100mg/ml)", "Amoxicilina 250 (50mg/ml)")
    )
    
    # Lógica para pre-llenar datos según la selección
    conc_preset = 0.0
    if "Ibuprofeno 2%" in tipo_med: conc_preset = 20.0
    elif "Ibuprofeno 4%" in tipo_med: conc_preset = 40.0
    elif "Paracetamol" in tipo_med: conc_preset = 100.0
    elif "Amoxicilina 500" in tipo_med: conc_preset = 100.0
    elif "Amoxicilina 250" in tipo_med: conc_preset = 50.0

# --- FORMULARIO DE DATOS ---
col1, col2 = st.columns(2)

with col1:
    peso = st.number_input("⚖️ Peso del niño (kg):", min_value=0.0, step=0.1, format="%.1f")

with col2:
    dosis_mg_kg = st.number_input("💊 Dosis recetada (mg/kg):", min_value=0.0, step=1.0, help="Ej: Ibuprofeno suele ser 10mg/kg para fiebre alta.")

st.markdown("### Concentración del Jarabe")
if tipo_med == "Manual (Personalizado)":
    concentracion = st.number_input("Concentración (mg/ml):", min_value=0.0, step=1.0, help="Mira la etiqueta: ¿Cuántos mg hay en cada ml?")
else:
    concentracion = st.number_input("Concentración (mg/ml):", value=conc_preset, disabled=True, help="Valor estándar para el medicamento seleccionado.")

# --- CÁLCULO Y RESULTADO ---
st.markdown("---")

if st.button("🧮 Calcular Dosis", type="primary", use_container_width=True):
    if peso > 0 and dosis_mg_kg > 0 and concentracion > 0:
        
        # Fórmula matemática
        volumen_ml = (peso * dosis_mg_kg) / concentracion
        
        # Redondear para facilitar lectura en jeringa
        resultado = round(volumen_ml, 2)
        
        st.success("✅ CÁLCULO EXITOSO")
        
        # Mostrar resultado grande
        st.markdown(f'<p class="big-font">Administrar: {resultado} ml</p>', unsafe_allow_html=True)
        
        # Detalles del cálculo
        with st.expander("Ver detalles del cálculo"):
            st.write(f"**Peso:** {peso} kg")
            st.write(f"**Dosis Total necesaria:** {peso * dosis_mg_kg} mg")
            st.write(f"**Concentración:** {concentracion} mg/ml")
            st.latex(r'''Volumen = \frac{Peso \times Dosis}{Concentración}''')
            st.write(f"**Cálculo:** ({peso} * {dosis_mg_kg}) / {concentracion} = {resultado} ml")
            
    else:
        st.warning("⚠️ Por favor completa todos los campos con valores mayores a 0.")
