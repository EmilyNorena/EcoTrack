"""
EcoTrack - MVP app.
Streamlit UI: natural language input → estimated CO2 and breakdown.
"""

import streamlit as st
from parser import parse
from emissions import estimate_total


st.set_page_config(page_title="EcoTrack", page_icon="🌱", layout="centered")

st.title("🌱 EcoTrack")
st.caption("Describe tu día y estima tu huella de carbono")

sentence = st.text_area(
    "Describe tus actividades en lenguaje natural",
    placeholder="Ej: Hoy comí carne de res y viajé 20 km en bus",
    height=100,
)

if st.button("Calcular emisiones de CO₂"):
    if not sentence.strip():
        st.warning("Escribe al menos una actividad.")
    else:
        parsed = parse(sentence)
        total_kg, breakdown = estimate_total(parsed)

        if not breakdown:
            st.info(
                "No se detectaron actividades de comida ni transporte. "
                "Prueba frases como: «Comí carne de res» o «Viajé 20 km en bus»."
            )
        else:
            st.metric("Emisiones estimadas (CO₂)", f"{total_kg:.1f} kg")
            st.subheader("Desglose")
            for item in breakdown:
                st.write(f"**{item.label}** — {item.kg_co2:.2f} kg CO₂")
                st.caption(item.detail)
