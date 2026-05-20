import streamlit as st
import json
import os

st.set_page_config(page_title="Spesa Intelligente", page_icon="🛒", layout="wide")

# Percorso del file generato dal bot
percorso_json = r"C:\Users\hp 8300pro\source\repos\testspesaintelligente\testspesaintelligente\offerte.json"

# Se il file esiste leggiamo i dati del bot, altrimenti mostriamo una lista vuota
if os.path.exists(percorso_json):
    with open(percorso_json, "r", encoding="utf-8") as f:
        DATABASE = json.load(f)
else:
    DATABASE = []

if 'carrello' not in st.session_state:
    st.session_state.carrello = []
if 'totale' not in st.session_state:
    st.session_state.totale = 0.0

# --- INTESTAZIONE ---
st.title("🛒 Spesa Intelligente")
st.markdown("#### *Dati live aggiornati tramite Bot Automatico*")
st.markdown("---")

if not DATABASE:
    st.warning("⚠️ Il database è vuoto. Avvia il bot dal terminale per scaricare i dati delle offerte!")
else:
    # FILTRI
    col_search, col_filter = st.columns([2, 1])
    with col_search:
        ricerca = st.text_input("🔍 Cerca un prodotto...")
    with col_filter:
        supermercati_disponibili = ["Tutti"] + list(set([p['supermercato'] for p in DATABASE]))
        filtro_supermercato = st.selectbox("🏬 Seleziona Punto Vendita", supermercati_disponibili)

    # Logica filtri
    prodotti_mostrati = DATABASE
    if ricerca:
        prodotti_mostrati = [p for p in prodotti_mostrati if ricerca.lower() in p['prodotto'].lower()]
    if filtro_supermercato != "Tutti":
        prodotti_mostrati = [p for p in prodotti_mostrati if p['supermercato'] == filtro_supermercato]

    # VETRINA
    st.markdown("<br>", unsafe_allow_html=True)
    if not prodotti_mostrati:
        st.warning("Nessun prodotto trovato.")
    else:
        cols = st.columns(3)
        for i, p in enumerate(prodotti_mostrati):
            with cols[i % 3]:
                st.image(p['immagine'], use_container_width=True)
                st.caption(f"🏬 {p['supermercato']}")
                st.subheader(p['prodotto'])
                st.write(f"**Prezzo:** {p['prezzo']:.2f} €")
                
                if st.button("🛒 Aggiungi al carrello", key=f"add_{i}_{p['prodotto']}", use_container_width=True):
                    st.session_state.carrello.append(p)
                    st.session_state.totale += p['prezzo']
                    st.toast(f"✅ {p['prodotto']} aggiunto!")
                    st.rerun()
                st.markdown("<br>", unsafe_allow_html=True)

# --- CARRELLO ---
st.sidebar.title("Il tuo Carrello 🛍️")
if len(st.session_state.carrello) == 0:
    st.sidebar.info("Il carrello è vuoto.")
else:
    for i, item in enumerate(st.session_state.carrello):
        st.sidebar.write(f"▪️ {item['prodotto']} - **{item['prezzo']:.2f} €**")
    st.sidebar.markdown("---")
    st.sidebar.metric(label="Totale Spesa", value=f"{st.session_state.totale:.2f} €")
    if st.sidebar.button("🗑️ Svuota Carrello", type="primary", use_container_width=True):
        st.session_state.carrello = []
        st.session_state.totale = 0.0
        st.rerun()