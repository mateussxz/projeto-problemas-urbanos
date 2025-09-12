# 📍 Projeto Pessoal - Registro de Problemas Urbanos

Este é um projeto pessoal desenvolvido em **Python + Streamlit para registrar e visualizar problemas em Recife, como buracos, iluminação, lixo acumulado, trânsito, entre outros.

O objetivo é permitir que cidadãos registrem ocorrências e visualizem os problemas no mapa em tabela, facilitando e acompanhamento e a gestão urbana.

---

## 🛠 Funcionalidade atuais

- Registrar ocorrências através de um formulário 📝
  - Descrição do problema
  - Categoria (Iluminação, BUraco, Lixo, Trânsito, Outro)
  - Latitude e Longitude
  - Data automática do registro
- Filtrar registros por **categoria** e **intervalo de datas** 🔎
- Visualizar registros em uma **tabela interativa** 📋
- Visualizar registros em um **mapa interativo** 🗺️

---

## 🚀 Próximos passos

- Gerar relatórios estatíscos 
- Implementar autenticação de usuários
- Melhorar a visualização e usabilidade do mapa

---

## 🔧 Tecnologias utilizadas

- Python 3.x
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [Folium](https://python-visualization.github.io/folium/)
- [streamlit-folium](https://github.com/randyzwitch/streamlit-folium)

---

## ⚙️ Como rodar o projeto

1. Clone o repositório:

```bash
git clone <URL_DO_REPOSITORIO>
cd <NOME_DA_PASTA>
```
2. Instale as dependências:
```bash
pip install streamlit pandas folium
```
3. Rode a aplicação:
```bash
streamlit run app.py
```
4. Acesse no navegador pelo endereço padrão:
https://localhost:8501 


💡 Observação

Este projeto está em andamento e faz parte do meu aprendizado e exploração pessoal. Futuramente pode evoluir com novas funcionalidades e melhorias.