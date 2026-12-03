import urllib.parse
import streamlit as st
from streamlit_geolocation import streamlit_geolocation

REGIAO_FIXA = "Taguatinga Sul"

st.set_page_config(
    page_title="GoPetDF Motorista • Taguatinga Sul",
    page_icon="🐾",
    layout="centered",
)


def link_maps(endereco: str) -> str:
    destino = urllib.parse.quote(f"{endereco}, {REGIAO_FIXA}, Brasília - DF")
    return f"https://www.google.com/maps/dir/?api=1&destination={destino}&travelmode=driving&dir_action=navigate"


def link_waze(endereco: str) -> str:
    destino = urllib.parse.quote(f"{endereco}, {REGIAO_FIXA}, Brasília - DF")
    return f"https://waze.com/ul?q={destino}&navigate=yes"


st.title("GoPetDF — Motorista")
st.caption(f"Somente leitura de corridas e navegação • {REGIAO_FIXA}")

# 1) Captura e envia localização atual do motorista para o Supabase
st.subheader("Minha localização")
loc = streamlit_geolocation()
if loc and loc.get("latitude") and loc.get("longitude"):
    lat = loc["latitude"]
    lon = loc["longitude"]
    st.success(f"GPS ativo: {lat:.6f}, {lon:.6f}")
    # Aqui você faz o upsert/update na tabela `motoristas` do Supabase com lat, lon e now()
else:
    st.info("Toque no alvo de localização para enviar o GPS ao painel do Admin.")

# 2) Corridas criadas pelo Admin (substitua esta lista por supabase.table("corridas").select(...).execute().data)
corridas = [
    {
        "id": 1,
        "pet": "Thor",
        "porte": "Pequeno",
        "residencia": "QSD 12, Casa 8",
        "pet_shop": "Pet Shop Patas de Ouro - CSB 4",
        "status": "Em andamento",
    }
]

st.subheader("Corridas atribuídas")
for c in corridas:
    with st.container(border=True):
        st.markdown(f"**Corrida #{c['id']}** — Pet: **{c['pet']}** ({c['porte']}) • `{c['status']}`")
        st.write(f"**Residência:** {c['residencia']}")
        st.write(f"**Pet shop selecionado:** {c['pet_shop']}")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Ir para a residência**")
            st.link_button("Abrir no Maps", link_maps(c["residencia"]), use_container_width=True)
            st.link_button("Abrir no Waze", link_waze(c["residencia"]), use_container_width=True)

        with col2:
            st.markdown("**Ir para o pet shop**")
            st.link_button("Abrir no Maps", link_maps(c["pet_shop"]), use_container_width=True)
            st.link_button("Abrir no Waze", link_waze(c["pet_shop"]), use_container_width=True)
