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
st.title("📍 Registro de Problemas Urbanos - Recife")


# Carregar dados salvos (se existir)
try:
    data = pd.read_csv("problemas.csv", parse_dates=["Data"])
except:
    data = pd.DataFrame(
        columns=["Descrição", "Categoria", "Latitude", "Longitude", "Data"]
    )


# Formulário
with st.form("registro"):
    descricao = st.text_input("Descrição do problema")
    categoria = st.selectbox(
        "Categoria", ["Iluminação", "Buraco", "Lixo", "Trânsito", "Outro"]
    )
    latitude = st.number_input("Latitude", format="%.6F")
    longitude = st.number_input("Longitude", format="%.6f")
    submit = st.form_submit_button("Registrar")

    if submit:
        novo = pd.DataFrame(
            [[descricao, categoria, latitude, longitude, datetime.now()]],
            columns=["Descrição", "Categoria",
                     "Latitude", "Longitude", "Data"],
        )
        data = pd.concat([data, novo], ignore_index=True)
        data.to_csv("problemas.csv", index=False)
        st.success("✅ Problemas registrados com sucesso!")

# -------------------
# Filtros
# -------------------
st.sidebar.header("🔎 Filtros")

categorias = ["Todas"] + sorted(data["Categoria"].unique().tolist())
categoria_filtro = st.sidebar.selectbox("Filtrar por categoria", categorias)

if not data.empty:
    data["Data"] = pd.to_datetime(data["Data"])  # garantir formato
    min_date, max_date = data["Data"].min(), data["Data"].max()
    data_inicio, data_fim = st.sidebar.date_input(
        "Intervalo de datas",
        [min_date, max_date] if not pd.isna(
            min_date) else [datetime.now(), datetime.now()],
    )

    # Aplicar filtros
    filtrado = data.copy()

    if categoria_filtro != "Todas":
        filtrado = filtrado[filtrado["Categoria"] == categoria_filtro]

    filtrado = filtrado[
        (filtrado["Data"].dt.date >= data_inicio)
        & (filtrado["Data"].dt.date <= data_fim)
    ]
else:
    filtrado = data

# Exibir tabela
st.subheader("📋 Problemas registrados")
st.dataframe(filtrado)

# Criar mapa
if not filtrado.empty:
    m = folium.Map(location=[-8.05, -34.09], zoom_start=13)

    for _, row in filtrado.iterrows():
        folium.Marker([row["Latitude"], row["Longitude"]],
                      popup=f"{row['Categoria']}: {row['Descrição']}"
                      ).add_to(m)

    st.subheader("🗺️ Mapa de Problemas")
    st_folium(m, width=700, height=700)
else:
    st.info("Nenhum problema encontrado com os filtros aplicados.")
