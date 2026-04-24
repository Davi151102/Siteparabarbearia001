import streamlit as st
from datetime import datetime

# --- CONFIGURAÇÃO DE TELA ---
st.set_page_config(page_title="Barber PRO Gold", page_icon="✂️", layout="centered")

# --- ESTILIZAÇÃO CSS AVANÇADA ---
st.markdown("""
    <style>
    .stApp { background-color: #0b0d10; color: #e0e0e0; }
    
    /* Card de Serviço Estilizado */
    .service-box {
        background: #161b22;
        border-radius: 15px;
        padding: 15px;
        border: 1px solid #30363d;
        margin-bottom: 10px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    /* Barra de Navegação Inferior (Simulada) */
    .nav-bar {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background: #161b22;
        display: flex;
        justify-content: space-around;
        padding: 10px;
        border-top: 1px solid #30363d;
        z-index: 100;
    }
    
    .fidelidade-card {
        background: linear-gradient(135deg, #d4af37 0%, #8a6d1d 100%);
        color: black;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-weight: bold;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SISTEMA DE NAVEGAÇÃO ---
if 'pagina' not in st.session_state:
    st.session_state.pagina = 'Agendar'

col_nav1, col_nav2, col_nav3 = st.columns(3)
with col_nav1:
    if st.button("📅 Agendar"): st.session_state.pagina = 'Agendar'
with col_nav2:
    if st.button("🏆 Fidelidade"): st.session_state.pagina = 'Fidelidade'
with col_nav3:
    if st.button("⚙️ Admin"): st.session_state.pagina = 'Admin'

st.divider()

# --- PÁGINA: AGENDAMENTO ---
if st.session_state.pagina == 'Agendar':
    st.title("Sua Melhor Versão")
    
    # Seleção de Barbeiro com "Foto" (Simulada)
    st.write("### 1. Escolha o Brabo:")
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        st.image("https://cdn-icons-png.flaticon.com/512/147/147144.png", width=70)
        if st.button("Marcos (Degradê)"): st.session_state.barbeiro = "Marcos"
    with col_b2:
        st.image("https://cdn-icons-png.flaticon.com/512/147/147142.png", width=70)
        if st.button("Felipe (Barba)"): st.session_state.barbeiro = "Felipe"

    st.write("### 2. O que vamos fazer?")
    servico = st.selectbox("", ["Corte Social", "Degradê", "Barba", "Combo VIP"], label_visibility="collapsed")
    
    st.write("### 3. Quando?")
    c1, c2 = st.columns(2)
    data = c1.date_input("Data", min_value=datetime.today())
    hora = c2.selectbox("Hora", ["09:00", "10:00", "14:00", "16:00"])

    nome = st.text_input("Seu Nome")
    
    if st.button("RESERVAR AGORA", use_container_width=True):
        st.success(f"Show, {nome}! Horário reservado com sucesso.")
        st.balloons()

# --- PÁGINA: FIDELIDADE ---
elif st.session_state.pagina == 'Fidelidade':
    st.title("Club Barber PRO")
    st.markdown("""
        <div class="fidelidade-card">
            <h2 style="margin:0;">Cartão Fidelidade</h2>
            <p>Você tem 6 de 10 selos</p>
            <div style="background: rgba(0,0,0,0.2); height: 10px; border-radius: 5px;">
                <div style="background: black; width: 60%; height: 10px; border-radius: 5px;"></div>
            </div>
            <p style="margin-top:10px;">Faltam apenas 4 cortes para o seu Próximo Grátis!</p>
        </div>
    """, unsafe_allow_html=True)
    st.info("Apresente este código no caixa: **BARBER-9922**")

# --- PÁGINA: ADMIN ---
elif st.session_state.pagina == 'Admin':
    st.title("Painel de Controle")
    password = st.text_input("Senha Admin", type="password")
    if password == "admin":
        st.write("### Agendamentos de Hoje")
        st.table({"Cliente": ["João", "Pedro"], "Hora": ["09:00", "10:00"], "Serviço": ["Corte", "Combo"]})
        st.metric("Caixa do Dia", "R$ 120,00")
  
