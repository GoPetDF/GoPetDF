import streamlit as st

REGIAO_FIXA = "Taguatinga Sul"

st.set_page_config(
    page_title="GoPetDF — Motorista (Taguatinga Sul)",
    page_icon="🐾",
    layout="centered",
)

if "pedidos" not in st.session_state:
    st.session_state.pedidos = [
        {
            "id": 101,
            "tutor": "Marina Costa",
            "pet": "Thor",
            "porte": "Pequeno (até 10 kg)",
            "regiao": REGIAO_FIXA,
            "origem": "QSD 12, Taguatinga Sul",
            "destino": "Clínica Veterinária na CSB 4, Taguatinga Sul",
            "km": 4.5,
            "acompanha": True,
            "valor": 29.0,
            "status": "Disponível",
            "motorista": "",
        },
        {
            "id": 102,
            "tutor": "Rafael Almeida",
            "pet": "Amora",
            "porte": "Médio (10 a 25 kg)",
            "regiao": REGIAO_FIXA,
            "origem": "QS 3, Taguatinga Sul",
            "destino": "Pet Shop na Pistão Sul, Taguatinga Sul",
            "km": 6.0,
            "acompanha": False,
            "valor": 34.0,
            "status": "Disponível",
            "motorista": "",
        },
    ]

st.title("GoPetDF — Motorista parceiro")
st.caption(f"Painel exclusivo do motorista • Região: {REGIAO_FIXA}")

nome_motorista = st.text_input("Nome do motorista", placeholder="Ex.: Carlos Henrique")
filtro_status = st.selectbox(
    "Filtrar corridas",
    ["Disponíveis", "Minhas corridas", "Concluídas", "Todas"],
)

pedidos_regiao = [
    p for p in st.session_state.pedidos if p.get("regiao") == REGIAO_FIXA
]

if filtro_status == "Disponíveis":
    lista = [p for p in pedidos_regiao if p["status"] == "Disponível"]
elif filtro_status == "Minhas corridas":
    lista = [
        p
        for p in pedidos_regiao
        if p["status"] in ("Aceita", "Em andamento")
        and (not nome_motorista or p["motorista"] == nome_motorista)
    ]
elif filtro_status == "Concluídas":
    lista = [p for p in pedidos_regiao if p["status"] == "Concluída"]
else:
    lista = pedidos_regiao

st.subheader(f"Corridas em {REGIAO_FIXA} ({len(lista)})")

if not lista:
    st.info("Nenhuma corrida encontrada para este filtro em Taguatinga Sul.")

for pedido in lista:
    with st.container(border=True):
        st.markdown(
            f"**Pedido #{pedido['id']}** — Pet: **{pedido['pet']}** ({pedido['porte']}) • **R$ {pedido['valor']:.2f}**"
        )
        st.write(f"**Tutor:** {pedido['tutor']} | **Distância:** {pedido['km']} km")
        st.write(f"**Partida:** {pedido['origem']}")
        st.write(f"**Destino:** {pedido['destino']}")
        st.write(
            f"**Tutor acompanha:** {'Sim' if pedido['acompanha'] else 'Não'} | **Status:** `{pedido['status']}`"
        )

        col1, col2 = st.columns(2)

        if pedido["status"] == "Disponível":
            if col1.button("Aceitar corrida", key=f"aceitar_{pedido['id']}"):
                if not nome_motorista.strip():
                    st.warning("Informe o seu nome de motorista antes de aceitar.")
                else:
                    pedido["status"] = "Aceita"
                    pedido["motorista"] = nome_motorista.strip()
                    st.rerun()

        elif pedido["status"] == "Aceita":
            if col1.button("Iniciar viagem", key=f"iniciar_{pedido['id']}"):
                pedido["status"] = "Em andamento"
                st.rerun()

        elif pedido["status"] == "Em andamento":
            if col1.button("Concluir corrida", key=f"concluir_{pedido['id']}"):
                pedido["status"] = "Concluída"
                st.rerun()

        if pedido["status"] in ("Aceita", "Em andamento"):
            if col2.button("Libertar pedido", key=f"libertar_{pedido['id']}"):
                pedido["status"] = "Disponível"
                pedido["motorista"] = ""
                st.rerun()
