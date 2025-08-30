'''
Passo 1 - Estrutura básica (formulário + lista)

- Criar um formulário para o usuário registrar o problema: descrição, categoria, localização (lat/long) e
opcionalmente uma foto.

- Salvar esses dados em um DataFrame (pode ser CSV no início, depois evoluímos para banco).

- Exibir os problemas cadastrados em uma tabela.

Passo 2 - Mapa interativo

- Usar folium + streamlit-folium para montar os problemas no mapa.

- Cada problema vira um marcador clicável com descrição.

'''

from streamlit_folium import st_folium
import folium
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Problemas Urbanos - Recife", layout="wide")
st.title("📍 Resgitro de Problemas Urbanos - Recife")


# Carregar dados salvos (se existir)
try:
    data = pd.read_csv("problemas.csv")
except:
    data = pd.DataFrame(
        columns=["Descrição", "Categoria", "Latitude", "Longitude", "Data"])


# Formulário
with st.form("registro"):
    descricao = st.text_input("Descrição do problema")
    categoria = st.selectbox(
        "Categoria", ["Iluminação", "Buraco", "Lixo", "Trânsito", "Outro"])
    latitude = st.number_input("Latitude", format="%.6F")
    longitude = st.number_input("Longitude", format="%.6f")
    submit = st.form_submit_button("Registrar")

    if submit:
        novo = pd.DataFrame([[descricao, categoria, latitude, longitude, datetime.now()]],
                            columns=["Descrição", "Categoria", "Latitude", "Longitude", "Data"])
        data = pd.concat([data, novo], ignore_index=True)
        data.to_csv("problemas.csv", index=False)
        st.success("✅ Problemas registrados com sucesso!")

# Exibir tabela
st.subheader("📋 Problemas registrados")
st.dataframe(data)

# Criar mapa
if not data.empty:
    m = folium.Map(location=[-8.05, -34.09], zoom_start=13)

    for _, row in data.iterrows():
        folium.Marker([row["Latitude"], row["Longitude"]],
                      popup=f"{row['Categoria']}: {row['Descrição']}"
                      ).add_to(m)

    st.subheader("🗺️ Mapa de Problemas")
    st_folium(m, width=700, height=700)
