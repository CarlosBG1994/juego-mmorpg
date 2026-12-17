# Prueba rápida de lógica
if st.button("Probar Motor de Juego"):
    st.session_state.x += 1
    st.session_state.hp -= 1
    st.write("✅ Lógica activa: Personaje movido y PV actualizado.")
    st.rerun()
