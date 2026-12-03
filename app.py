import uuid
import streamlit as st

st.set_page_config(page_title="GoPetDF", layout="centered")

REGIOES_DF = [
    "Taguatinga Sul",
]

TAXA_PORTE = {
    "Pequeno (até 10 kg)": 4.00,
    "Médio (10 a 25 kg)": 9.00,
    "Grande (acima de 25 kg)": 16.00,
}

if "pedidos" not in st.session_state:
    st.session_state.pedidos = []

st.title("GoPetDF")
st.caption("App de pedidos de transporte pet — Taguatinga Sul")

perfil = st.radio("Modo de uso", ["Pedir corrida (Tutor)", "Motorista parceiro"], horizontal=True)

if perfil == "Pedir corrida (Tutor)":
    with st.form("form_pedido_gopetdf"):
        tutor_nome = st.text_input("Seu nome", placeholder="Ex.: João Silva")
        pet_nome = st.text_input("Nome do pet", placeholder="Ex.: Thor")

        col1, col2 = st.columns(2)
        with col1:
            regiao = st.selectbox("Região do DF", REGIOES_DF)
        with col2:
            porte = st.selectbox("Porte do pet", list(TAXA_PORTE.keys()))

        origem = st.text_input("Local de partida", placeholder="Ex.: QSD 12, Taguatinga Sul")
        destino = st.text_input("Destino", placeholder="Ex.: Clínica Veterinária na CSB 4, Taguatinga Sul")
        distancia_km = st.slider("Distância estimada (km)", min_value=1.0, max_value=60.0, value=5.0, step=0.5)
        tutor_acompanha = st.checkbox("Tutor acompanhará o pet durante a viagem", value=True)

        tarifa_base = 12.00
        preco_km = 2.60
        valor_estimado = tarifa_base + (distancia_km * preco_km) + TAXA_PORTE[porte]
        valor_formatado = f"R$ {valor_estimado:.2f}".replace(".", ",")

        st.metric("Valor estimado do pedido", valor_formatado)
        enviar = st.form_submit_button("Fazer pedido")

    if enviar:
        if not tutor_nome.strip() or not pet_nome.strip() or not origem.strip() or not destino.strip():
            st.error("Preencha o seu nome, o nome do pet, a partida e o destino.")
        else:
            novo_pedido = {
                "id": str(uuid.uuid4())[:6].upper(),
                "tutor": tutor_nome.strip(),
                "pet": pet_nome.strip(),
                "porte": porte,
                "regiao": regiao,
                "origem": origem.strip(),
                "destino": destino.strip(),
                "km": distancia_km,
                "acompanha": "Sim" if tutor_acompanha else "Não",
                "valor": valor_formatado,
                "status": "Aguardando motorista",
            }
            st.session_state.pedidos.insert(0, novo_pedido)
            st.success(f"Pedido #{novo_pedido['id']} criado para {novo_pedido['pet']} ({novo_pedido['valor']}).")

    st.divider()
    st.subheader("Meus pedidos")
    if not st.session_state.pedidos:
        st.info("Ainda não há pedidos registados.")
    else:
        for p in st.session_state.pedidos:
            st.write(
                f"**#{p['id']}** — Pet: **{p['pet']}** ({p['porte']}) | "
                f"{p['origem']} -> {p['destino']} ({p['regiao']}) | "
                f"**{p['valor']}** | Estado: **{p['status']}**"
            )

else:
    st.subheader("Pedidos disponíveis — Taguatinga Sul")
    if not st.session_state.pedidos:
        st.info("Nenhum pedido disponível no momento.")
    else:
        for idx, p in enumerate(st.session_state.pedidos):
            st.write(
                f"**#{p['id']}** — Tutor: {p['tutor']} | Pet: **{p['pet']}** ({p['porte']}) | "
                f"{p['origem']} -> {p['destino']} | **{p['valor']}** | Estado: **{p['status']}**"
            )
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Aceitar pedido", key=f"aceitar_{p['id']}_{idx}"):
                    st.session_state.pedidos[idx]["status"] = "Aceite pelo motorista"
                    st.rerun()
            with c2:
                if st.button("Concluir corrida", key=f"concluir_{p['id']}_{idx}"):
                    st.session_state.pedidos[idx]["status"] = "Concluída"
                    st.rerun()