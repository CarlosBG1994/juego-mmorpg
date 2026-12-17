# --- EN modulos/app.py (Lógica de selección actualizada) ---
import streamlit as st
from modulos.razas_y_clases import (
    RAZAS_HABILITADAS, obtener_clases_disponibles, obtener_plantilla_creacion, 
    obtener_info_visual, obtener_lore_clase, resolver_nombre_clase
)

# [ ... código previo de inicialización ...]

# --- PANTALLA 1: CREACIÓN DE PERSONAJE INTELIGENTE ---
st.title("⚔️ Snd-Worlds: Selector de Héroe")

raza_sel = st.selectbox("Elige tu Raza:", RAZAS_HABILITADAS)
clase_raw = st.selectbox("Elige tu Clase:", obtener_clases_disponibles(raza_sel))

# Resolución automática de nombre cultural (Protocolo de compatibilidad)
clase_sel = resolver_nombre_clase(clase_raw, raza_sel)

# Obtener datos de la base de datos maestra (Razas y Clases)
info_visual = obtener_info_visual(raza_sel, clase_sel)
lore = obtener_lore_clase(clase_sel)
plantilla = obtener_plantilla_creacion(raza_sel)

# Mostrar info al jugador
st.info(f"**Lore:** {lore}")
st.write(f"**Estética:** {info_visual['descripcion_completa']}")

# Editor Visual con Filtros Dinámicos
st.subheader("Personalización Física")
genero = st.selectbox("Género:", plantilla["genero"])
piel = st.selectbox("Tono de piel:", plantilla["tonos_piel"])

# Ejemplo de filtro dinámico: Si la raza no tiene cabello, el campo se oculta
if "cabello" in plantilla:
    estilo = st.selectbox("Estilo de cabello:", plantilla["cabello"]["estilos"])
    color = st.selectbox("Color de cabello:", plantilla["cabello"]["colores"])

rasgos = st.multiselect("Rasgos faciales:", plantilla["rasgos_faciales"])
altura = st.slider("Altura:", 1, 100, 50)
