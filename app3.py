import streamlit as st
import random
from datetime import datetime
from supabase import create_client, Client

# 1. Configuração da Página
st.set_page_config(layout="wide", page_title="Arena STPA")

# 2. Conexão com o Supabase (Lê as chaves dos secrets do Streamlit)
@st.cache_resource
def init_connection():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

supabase: Client = init_connection()

# 3. Função para ler os arquivos .md
def ler_arquivo(caminho):
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            texto = f.read()
            return texto.replace('\n', '  \n') # Força quebra de linha no markdown
    except FileNotFoundError:
        return f"*(Arquivo não encontrado: {caminho})*"

# 4. Geração das Rodadas de Avaliação
documentos = ["doc_001", "doc_002", "doc_003"]
pares = ["par1", "par2"]
rodadas = [{"doc_id": d, "par_id": p} for d in documentos for p in pares]

# 5. Gerenciamento de Estado
if 'current_idx' not in st.session_state:
    st.session_state.current_idx = 0
    st.session_state.swapped = random.choice([True, False])

# 6. Registrar o Voto no Supabase (PostgreSQL)
def registrar_voto(escolha):
    rodada_atual = rodadas[st.session_state.current_idx]
    
    if escolha == "Empate":
        vencedor = "Empate"
    elif (escolha == "A" and not st.session_state.swapped) or (escolha == "B" and st.session_state.swapped):
        vencedor = "SHACO-Llama"
    else:
        vencedor = "ChatGPT"

    posicao_shaco = "B" if st.session_state.swapped else "A"
    
    # Preparar o dado JSON para enviar ao Supabase
    novo_voto = {
        "doc_id": rodada_atual["doc_id"],
        "par_id": rodada_atual["par_id"],
        "vencedor": vencedor,
        "posicao_shaco": posicao_shaco
    }
    
    # Inserir no banco de dados com um comando simples
    supabase.table("votos").insert(novo_voto).execute()

    # Avançar a página
    if st.session_state.current_idx < len(rodadas) - 1:
        st.session_state.current_idx += 1
        st.session_state.swapped = random.choice([True, False])
    else:
        st.session_state.current_idx = "FIM"

# 7. Interface da Arena
st.title("🛡️ Arena STPA: Avaliação Cega")

if st.session_state.current_idx == "FIM":
    st.success("🎉 Avaliação concluída! Suas respostas foram salvas de forma segura no banco de dados. Muito obrigado pelo seu tempo.")
else:
    total_rodadas = len(rodadas)
    rodada_atual = st.session_state.current_idx + 1
    st.progress(rodada_atual / total_rodadas, text=f"Progresso da Avaliação: {rodada_atual} de {total_rodadas}")
    
    info_rodada = rodadas[st.session_state.current_idx]
    doc_id = info_rodada["doc_id"]
    par_id = info_rodada["par_id"]
    
    # Carregar os textos
    conops_text = ler_arquivo(f"dados/conops/{doc_id}.md")
    shaco_text = ler_arquivo(f"dados/shaco/{doc_id}_{par_id}.md")
    chatgpt_text = ler_arquivo(f"dados/chatgpt/{doc_id}_{par_id}.md")
    
    st.markdown(f"### 📄 Concept of Operations ({doc_id})")
    with st.container(border=True):
        st.markdown(conops_text[:2000])
    
    st.divider()
    
    texto_a = chatgpt_text if st.session_state.swapped else shaco_text
    texto_b = shaco_text if st.session_state.swapped else chatgpt_text
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Modelo A")
        with st.container(height=450, border=True):
            st.markdown(texto_a)
        st.button("🏆 O Modelo A é melhor", use_container_width=True, key=f"btn_a_{rodada_atual}", on_click=registrar_voto, args=("A",))
        
    with col2:
        st.subheader("Modelo B")
        with st.container(height=450, border=True):
            st.markdown(texto_b)
        st.button("🏆 O Modelo B é melhor", use_container_width=True, key=f"btn_b_{rodada_atual}", on_click=registrar_voto, args=("B",))
        
    st.markdown("<br>", unsafe_allow_html=True)
    st.button("Empate (ambos têm a mesma qualidade)", use_container_width=True, key=f"btn_empate_{rodada_atual}", on_click=registrar_voto, args=("Empate",))
