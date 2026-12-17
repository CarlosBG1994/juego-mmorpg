import streamlit as st
import os
import json
import time

st.set_page_config(page_title="Snd-Worlds - Continente Primordial", layout="centered")

# --- CAPITALES Y REINOS POR RAZA (REGLA FUNDAMENTAL) ---
REINOS_POR_RAZA = {
    "Hombre Bestia": {
        "zona": "Claro Ancestral (Reino de las Bestias)",
        "icono": "🐾",
        "color_terreno": "#2d4a22",
        "simbolo_terreno": "🌿"
    },
    "Humano": {
        "zona": "Corona de Luz (Reino Humano)",
        "icono": "👑",
        "color_terreno": "#4a3c1a",
        "simbolo_terreno": "🏰"
    },
    "Elfo": {
        "zona": "Árbol de la Aurora (Reino Élfico)",
        "icono": "🏹",
        "color_terreno": "#1a403a",
        "simbolo_terreno": "🍃"
    },
    "Enano": {
        "zona": "Baluarte Forjaeterna (Reino Enano)",
        "icono": "⚒️",
        "color_terreno": "#3d322a",
        "simbolo_terreno": "⛰️"
    }
}

CLASES_DISPONIBLES = {
    "Humano": ["Caballero", "Paladín", "Mago de Batalla", "Púgil", "Asesino", "Explorador", "Invocador", "Clérigo"],
    "Elfo": ["Guardabosques", "Alcaide", "Druida", "Espadachín Silvano", "Monje del Viento (Púgil)", "Acechador Nocturno (Asesino)", "Mago de Batalla", "Invocador"],
    "Enano": ["Guerrero Pesado", "Defensor Rúnico de Asedio", "Campeón Rúnico", "Luchador de Puño de Hierro (Púgil)", "Ballestero (Explorador)", "Asesino", "Mago de Batalla", "Invocador", "Clérigo"],
    "Hombre Bestia": ["Campeón", "Acechador Salvaje", "Chamán Primordial", "Púgil", "Asesino", "Explorador", "Mago de Batalla", "Invocador", "Clérigo"]
}

SUBFORMAS_HOMBRE_BESTIA = [
    "Hombre Lobo", "Hombre Pantera", "Hombre Tigre", "Hombre León",
    "Hombre Mono", "Hombre Tortuga", "Hombre Panda"
]

ESTADO_MUNDO_PATH = "world_state.json"

# --- GESTOR DE ESTADO COMPARTIDO (MULTIJUGADOR) ---
def leer_mundo() -> dict:
    if not os.path.exists(ESTADO_MUNDO_PATH):
        return {"jugadores": {}}
    try:
        with open(ESTADO_MUNDO_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"jugadores": {}}

def guardar_mundo(datos: dict):
    try:
        tmp = f"{ESTADO_MUNDO_PATH}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False)
        os.replace(tmp, ESTADO_MUNDO_PATH)
    except Exception:
        pass

# --- INICIALIZACIÓN DE SESIÓN LOCAL ---
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False
if "nombre" not in st.session_state:
    st.session_state.nombre = ""
if "raza" not in st.session_state:
    st.session_state.raza = "Hombre Bestia"
if "clase" not in st.session_state:
    st.session_state.clase = "Púgil"
if "subforma" not in st.session_state:
    st.session_state.subforma = "Hombre Tigre"
if "x" not in st.session_state:
    st.session_state.x = 0
if "y" not in st.session_state:
    st.session_state.y = 0
if "hp" not in st.session_state:
    st.session_state.hp = 100
if "hp_max" not in st.session_state:
    st.session_state.hp_max = 100
if "mp" not in st.session_state:
    st.session_state.mp = 50
if "mp_max" not in st.session_state:
    st.session_state.mp_max = 50
if "zona" not in st.session_state:
    st.session_state.zona = REINOS_POR_RAZA["Hombre Bestia"]["zona"]

# --- PANTALLA 1: CREACIÓN / INGRESO DE PERSONAJE ---
if not st.session_state.autenticado:
    st.title("⚔️ Snd-Worlds: Continente Primordial")
    st.markdown("Forja tu leyenda en las tierras sagradas de los 4 Reinos.")

    nombre_input = st.text_input("Nombre de tu aventurero:", value=st.session_state.nombre or "Elros")
    raza_sel = st.selectbox("Raza:", list(REINOS_POR_RAZA.keys()), index=0)
    
    subforma_sel = None
    if raza_sel == "Hombre Bestia":
        subforma_sel = st.selectbox("Sub-forma:", SUBFORMAS_HOMBRE_BESTIA, index=2)

    clases = CLASES_DISPONIBLES.get(raza_sel, ["Aventurero"])
    clase_sel = st.selectbox("Clase:", clases, index=3 if "Púgil" in clases else 0)

    zona_inicial = REINOS_POR_RAZA[raza_sel]["zona"]
    st.info(f"📍 Tu punto de partida será: **{zona_inicial}**")

    if st.button("🌟 Entrar al Mundo", use_container_width=True):
        st.session_state.nombre = nombre_input.strip() if nombre_input.strip() else "Aventurero"
        st.session_state.raza = raza_sel
        st.session_state.clase = clase_sel
        st.session_state.subforma = subforma_sel
        st.session_state.zona = zona_inicial
        st.session_state.x = 0
        st.session_state.y = 0
        st.session_state.autenticado = True

        mundo = leer_mundo()
        mundo["jugadores"][st.session_state.nombre] = {
            "raza": raza_sel,
            "clase": clase_sel,
            "subforma": subforma_sel,
            "x": 0,
            "y": 0,
            "zona": zona_inicial,
            "hp": st.session_state.hp,
            "ultimo_mov": time.time()
        }
        guardar_mundo(mundo)
        st.rerun()

# --- PANTALLA 2: JUEGO EN VIVO CON MAPA GRÁFICO ---
else:
    info_reino = REINOS_POR_RAZA.get(st.session_state.raza, REINOS_POR_RAZA["Hombre Bestia"])
    
    # Encabezado
    st.markdown(f"### {info_reino['icono']} {st.session_state.nombre} — {st.session_state.clase} ({st.session_state.raza})")
    st.caption(f"📍 Reino: **{st.session_state.zona}** | Coordenadas: `({st.session_state.x}, {st.session_state.y})`")

    # Barras de Vida (PV) y Maná (PM)
    col_pv, col_pm = st.columns(2)
    with col_pv:
        st.progress(st.session_state.hp / st.session_state.hp_max, text=f"❤️ PV: {st.session_state.hp}/{st.session_state.hp_max}")
    with col_pm:
        st.progress(st.session_state.mp / st.session_state.mp_max, text=f"🔷 PM: {st.session_state.mp}/{st.session_state.mp_max}")

    # Sincronización en el estado del servidor
    mundo = leer_mundo()
    mundo["jugadores"][st.session_state.nombre] = {
        "raza": st.session_state.raza,
        "clase": st.session_state.clase,
        "subforma": st.session_state.subforma,
        "x": st.session_state.x,
        "y": st.session_state.y,
        "zona": st.session_state.zona,
        "hp": st.session_state.hp,
        "ultimo_mov": time.time()
    }
    guardar_mundo(mundo)

    # Jugadores presentes en la misma zona
    ahora = time.time()
    jugadores_cercanos = {}
    for p_nom, p_dat in mundo.get("jugadores", {}).items():
        if ahora - p_dat.get("ultimo_mov", 0) < 300 and p_dat.get("zona") == st.session_state.zona:
            jugadores_cercanos[p_nom] = p_dat

    # --- RENDERIZADOR DEL MAPA GRÁFICO (CUADRÍCULA 7x7) ---
    st.markdown("#### 🗺️ Mapa del Territorio")
    radio_vision = 3  # Visión de 7x7 casillas alrededor del jugador
    
    lineas_mapa_html = []
    lineas_mapa_html.append("<div style='background-color:#14171a; padding:12px; border-radius:10px; border:2px solid #3b4252;'>")
    lineas_mapa_html.append("<table style='margin:auto; border-collapse:collapse;'>")

    for dy in range(radio_vision, -radio_vision - 1, -1):
        lineas_mapa_html.append("<tr>")
        for dx in range(-radio_vision, radio_vision + 1):
            casilla_x = st.session_state.x + dx
            casilla_y = st.session_state.y + dy

            # Contenido de la casilla
            es_jugador_local = (dx == 0 and dy == 0)
            contenido = info_reino["simbolo_terreno"]
            bg_casilla = info_reino["color_terreno"]
            borde = "1px solid #232830"
            tooltip = f"Coordenadas: ({casilla_x}, {casilla_y})"

            # Comprobar si hay otro jugador en esta casilla
            otro_aqui = None
            for p_nom, p_dat in jugadores_cercanos.items():
                if p_nom != st.session_state.nombre and p_dat.get("x") == casilla_x and p_dat.get("y") == casilla_y:
                    otro_aqui = p_nom
                    break

            if es_jugador_local:
                contenido = info_reino["icono"]
                bg_casilla = "#8b6f20"
                borde = "2px solid #ffd700"
                tooltip = f"Tú ({st.session_state.nombre})"
            elif otro_aqui:
                contenido = "👤"
                bg_casilla = "#2b3e50"
                borde = "2px solid #4fc3f7"
                tooltip = f"Aventurero: {otro_aqui}"

            celda_html = (
                f"<td title='{tooltip}' style='width:38px; height:38px; text-align:center; "
                f"vertical-align:middle; font-size:18px; background-color:{bg_casilla}; "
                f"border:{borde}; border-radius:4px; cursor:default;'>"
                f"{contenido}"
                f"</td>"
            )
            lineas_mapa_html.append(celda_html)
        lineas_mapa_html.append("</tr>")

    lineas_mapa_html.append("</table>")
    lineas_mapa_html.append(
        f"<div style='text-align:center; font-size:12px; color:#a0aab5; margin-top:8px;'>"
        f"{info_reino['icono']} Tú ({st.session_state.nombre}) | 👤 Otros jugadores | {info_reino['simbolo_terreno']} Terreno de {info_reino['zona'].split('(')[0].strip()}"
        f"</div>"
    )
    lineas_mapa_html.append("</div>")

    st.markdown("".join(lineas_mapa_html), unsafe_allow_html=True)

    st.divider()

    # --- CONTROLES DE MOVIMIENTO (JOYSTICK TÁCTIL) ---
    st.markdown("#### 🎮 Controles de Exploración")
    c1, c2, c3 = st.columns([1, 1, 1])
    with c2:
        if st.button("⬆️ ARRIBA", use_container_width=True):
            st.session_state.y += 1
            st.rerun()

    c4, c5, c6 = st.columns([1, 1, 1])
    with c4:
        if st.button("⬅️ IZQ", use_container_width=True):
            st.session_state.x -= 1
            st.rerun()
    with c5:
        if st.button("⚔️ ATACAR", use_container_width=True):
            if st.session_state.mp >= 5:
                st.session_state.mp -= 5
                st.toast(f"¡Ataque ejecutado! Has usado 5 PM. Te quedan {st.session_state.mp} PM.", icon="💥")
            else:
                st.toast("¡No tienes suficiente Maná (PM)!", icon="⚠️")
            st.rerun()
    with c6:
        if st.button("➡️ DER", use_container_width=True):
            st.session_state.x += 1
            st.rerun()

    c7, c8, c9 = st.columns([1, 1, 1])
    with c8:
        if st.button("⬇️ ABAJO", use_container_width=True):
            st.session_state.y -= 1
            st.rerun()

    # --- GESTIÓN DE ACCIONES Y SINCRONIZACIÓN ---
    col_sync, col_logout = st.columns(2)
    with col_sync:
        if st.button("🔄 Sincronizar Mapa", use_container_width=True):
            # Regenerar un poco de PM al sincronizar (descanso)
            if st.session_state.mp < st.session_state.mp_max:
                st.session_state.mp = min(st.session_state.mp_max, st.session_state.mp + 2)
            st.rerun()
    with col_logout:
        if st.button("🚪 Cambiar Personaje", use_container_width=True):
            st.session_state.autenticado = False
            st.rerun()

    # Lista de jugadores visibles
    with st.expander(f"👥 Aventureros en {st.session_state.zona} ({len(jugadores_cercanos)})"):
        for nom, dat in jugadores_cercanos.items():
            icono = "👑" if nom == st.session_state.nombre else "👤"
            st.write(f"{icono} **{nom}** — {dat.get('raza')} ({dat.get('clase')}) en posición `({dat.get('x')}, {dat.get('y')})`")
