import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de Primer Grado", page_icon="🧮")

st.title("🧮 Resolver ecuaciones de primer grado")

# Generar una ecuación de la forma ax + b = c
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)

a = st.session_state.a
b = st.session_state.b
c = st.session_state.c

# Mostrar ecuación
st.write(f"Resuelve la ecuación: **{a}x + {b} = {c}**")

# Calcular solución
solucion = (c - b) / a

# Campo para respuesta (solo enteros)
respuesta = st.number_input("Tu respuesta para x:", step=1, format="%d")

# Botón para verificar
if st.button("Verificar respuesta"):
    if respuesta == solucion:
        st.success("¡Correcto! 🎉")
        st.balloons()
        # Reiniciar ecuación para otro intento
        st.session_state.a = random.randint(1, 10)
        st.session_state.b = random.randint(-10, 10)
        st.session_state.c = random.randint(-10, 10)
    else:
        st.error("❌ Incorrecto, inténtalo de nuevo.")
