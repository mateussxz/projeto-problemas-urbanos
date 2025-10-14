from streamlit_folium import st_folium
import folium
import streamlit as st
import pandas as pd
from datetime import datetime
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

st.set_page_config(page_title="Problemas Urbanos - Recife", layout="wide")
st.title("📍 Registro de Problemas Urbanos - Recife")

# -------------------
# Carregar variáveis do .env
# -------------------
load_dotenv()
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# -------------------
# Funções de banco de dados
# -------------------


def conectar():
    try:
        conexao = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return conexao
    except Error as e:
        st.error(f"Erro ao conectar ao banco: {e}")
        return None


def criar_tabela():
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS problemas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                descricao TEXT NOT NULL,
                categoria VARCHAR(50) NOT NULL,
                latitude DOUBLE NOT NULL,
                longitude DOUBLE NOT NULL,
                data DATETIME NOT NULL
            )
         """)
        conexao.commit()
        cursor.close()
        conexao.close()


def adicionar_problema(descricao, categoria, latitude, longitude):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        sql = "INSERT INTO problemas (descricao, categoria, latitude, longitude, data) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(sql, (descricao, categoria, latitude,
                             longitude, datetime.now()))
        conexao.commit()
        cursor.close()
        conexao.close()


def buscar_problemas():
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM problemas")
        resultados = cursor.fetchall()
        cursor.close()
        conexao.close()

        # Garantir que o DataFrame sempre tenha as colunas corretas
        df = pd.DataFrame(resultados, columns=[
                          "id", "descricao", "categoria", "latitude", "longitude", "data"])

       # st.write("🔍 Dados retornados do banco de dados:", df)
        return df

    # caso não consiga conectar
    df = pd.DataFrame(columns=["id", "descricao",
                      "categoria", "latitude", "longitude", "data"])
    st.write(
        "❌ Não foi possível conectar ao banco de dados, retornando DataFrame vazio", df)
    return df


# -------------------
# Inicializar banco e tabela
# -------------------
criar_tabela()

# -------------------
# Formulário de registro
# -------------------
with st.form("Registro"):
    descricao = st.text_input("Descrição do problema")
    categoria = st.selectbox(
        "Categoria", ["Iluminação", "Buraco", "Lixo", "Trânsito", "Outro"]
    )
    latitude = st.number_input("Latitude", format="%.6f")
    longitude = st.number_input("Longitude", format="%.6f")
    submit = st.form_submit_button("Registrar")

    if submit:
        adicionar_problema(descricao, categoria, latitude, longitude)
        st.success("✅ Problema registrado com sucesso!")

# -------------------
# Carregar dados do banco
# -------------------
data = buscar_problemas()
if not data.empty:
    data["data"] = pd.to_datetime(data["data"])

# -------------------
# Filtros
# -------------------
st.sidebar.header("🔎 Filtros")
categorias = ["Todas"] + sorted(data["categoria"].unique().tolist())
categoria_filtro = st.sidebar.selectbox("Filtrar por categoria", categorias)

if not data.empty:
    min_date, max_date = data["data"].min(), data["data"].max()
    data_inicio, data_fim = st.sidebar.date_input(
        "Intervalo de datas",
        [min_date, max_date] if not pd.isna(
            min_date) else [datetime.now(), datetime.now()],
    )

    filtrado = data.copy()
    if categoria_filtro != "Todas":
        filtrado = filtrado[filtrado["categoria"] == categoria_filtro]

    filtrado = filtrado[
        (filtrado["data"].dt.date >= data_inicio) &
        (filtrado["data"].dt.date <= data_fim)
    ]
else:
    filtrado = data

# -------------------
# Exibir tabela
# -------------------
st.subheader("📋 Problemas Registrados")
st.dataframe(filtrado)

# -------------------
# Criar mapa
# -------------------
if not filtrado.empty:
    m = folium.Map(
        location=[filtrado.iloc[0]["latitude"],
                  filtrado.iloc[0]["longitude"]], zoom_start=13,
    )

    for _, row in filtrado.iterrows():
        folium.Marker(
            location=[row["latitude"], row["longitude"]],
            popup=f"{row['categoria']}: {row['descricao']}",
            tooltip=row['categoria'],
        ).add_to(m)

    st.subheader("🗺️ Mapa de Problemas")
    st_folium(m, width=700, height=500)
else:
    st.info("Nenhum problema encontrado com os filtros aplicados.")
