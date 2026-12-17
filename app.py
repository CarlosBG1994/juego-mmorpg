import streamlit as st 



from modulos.integrador import Jugador 



 



st.set_page_config(page_title="Snd-Worlds", layout="centered") 



if 'pj' not in st.session_state: st.session_state.pj = Jugador("Elros", "Hombre Bestia", "Pógil") 



if 'x' not in st.session_state: st.session_state.x, st.session_state.y = 0, 0 



st.title("Snd-Worlds") 



st.write(f"Posición: ({st.session_state.x}, {st.session_state.y})") 



c1, c2, c3 = st.columns(3) 



if c2.button("Arriba", key="b_446"): st.session_state.y += 1; st.rerun() 



c_izq, c_centro, c_der = st.columns(3) 



if c_izq.button("Izquierda", key="b_548"): st.session_state.x -= 1; st.rerun() 



if c_der.button("Derecha", key="b_627"): st.session_state.x += 1; st.rerun() 



if c2.button("Abajo", key="b_703"): st.session_state.y -= 1; st.rerun() 



