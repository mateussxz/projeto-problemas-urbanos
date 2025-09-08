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
import os

st.set_page_config(page_title="Problemas Urbanos - Recife", layout="wide")
st.title("📍 Registro de Problemas Urbanos - Recife")

# Pasta para salvar fotos
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Carregar dados salvos (se existir)
try:
    data = pd.read_csv("problemas.csv", parse_dates=["Data"])
except:
    data = pd.DataFrame(
        columns=["Descrição", "Categoria",
                 "Latitude", "Longitude", "Data", "Foto"]
    )

# -------------------
# Formulário
# -------------------
with st.form("registro"):
    descricao = st.text_input("Descrição do problema")
    categoria = st.selectbox(
        "Categoria", ["Iluminação", "Buraco", "Lixo", "Trânsito", "Outro"]
    )
    latitude = st.number_input("Latitude", format="%.6F")
    longitude = st.number_input("Longitude", format="%.6f")
    foto = st.file_uploader("Upload de foto (opcional)",
                            type=["jpg", "jpeg", "png"])
    submit = st.form_submit_button("Registrar")

    if submit:
        foto_path = None
        if foto:
            foto_path = os.path.join(UPLOAD_DIR, foto.name)
            with open(foto_path, "wb") as f:
                f.write(foto.getbuffer())

        novo = pd.DataFrame(
            [[descricao, categoria, latitude, longitude, datetime.now(),
              foto_path]],
            columns=["Descrição", "Categoria",
                     "Latitude", "Longitude", "Data", "Foto"],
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

# -------------------
# Exibir tabela
# -------------------
st.subheader("📋 Problemas registrados")
if not filtrado.empty:
    if "Foto" not in filtrado.columns:
        filtrado["Foto"] = None

    display_data = filtrado.copy()
    display_data["Foto"] = display_data["Foto"].apply(
        lambda x: "Sem foto" if pd.isna(x) else "📷"
    )
    st.dataframe(display_data[["Descrição", "Categoria",
                 "Latitude", "Longitude", "Data", "Foto"]])

    # Mostrar imagens separadas
    if not filtrado.empty:
        for i, row in filtrado.iterrows():
            if pd.notna(row["Foto"]) and os.path.exists(row["Foto"]):
                st.image(
                    row["Foto"], caption=f"{row['Categoria']}: {row['Descrição']}", width=300
                )
    else:
        st.info("Nenhum problema encontrado com os filtros aplicados")

# -------------------
# Criar mapa
# -------------------
if not filtrado.empty:
    m = folium.Map(location=[-8.05, -34.09], zoom_start=13)

    for _, row in filtrado.iterrows():
        popup_text = f"{row['Categoria']}: {row['Descrição']}"
        if pd.notna(row["Foto"]) and os.path.exists(row["Foto"]):
            popup_text += f"<br><img src='{row['Foto']}' width='150'>"
        folium.Marker([row["Latitude"], row["Longitude"]],
                      popup=popup_text).add_to(m)

    st.subheader("🗺️ Mapa de Problemas")
    st_folium(m, width=700, height=700, key="mapa_principal")
