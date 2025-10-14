# 📍 Registro de Problemas Urbanos

Este é um projeto pessoal desenvolvido em **Python + Streamlit** para registrar e visualizar problemas em Recife, como buracos, iluminação, lixo acumulado, trânsito, entre outros.

O objetivo é permitir que cidadãos registrem ocorrências e visualizem os problemas em **tabela e mapa**, facilitando o acompanhamento e a gestão urbana.  

💾 **Agora com banco de dados MySQL integrado**, permitindo que os registros sejam salvos de forma persistente.

---

## 🛠 Funcionalidades atuais

- Registrar ocorrências através de um formulário 📝  
  - Descrição do problema  
  - Categoria (Iluminação, Buraco, Lixo, Trânsito, Outro)  
  - Latitude e Longitude  
  - Data automática do registro  
- Filtrar registros por **categoria** e **intervalo de datas** 🔎  
- Visualizar registros em uma **tabela interativa** 📋  
- Visualizar registros em um **mapa interativo** 🗺️  
- **Persistência dos dados** usando MySQL, garantindo que os registros não se percam ao fechar a aplicação 💾  

---

## 🚀 Próximos passos

- Gerar relatórios estatísticos 📊  
- Implementar autenticação de usuários 🔐  
- Melhorar a visualização e usabilidade do mapa 🗺️  

---

## 🔧 Tecnologias utilizadas

- Python 3.x  
- [Streamlit](https://streamlit.io/)  
- [Pandas](https://pandas.pydata.org/)  
- [Folium](https://python-visualization.github.io/folium/)  
- [streamlit-folium](https://github.com/randyzwitch/streamlit-folium)  
- [MySQL](https://www.mysql.com/)  
- [python-dotenv](https://pypi.org/project/python-dotenv/)  
- [mysql-connector-python](https://pypi.org/project/mysql-connector-python/)  

---

## ⚙️ Como rodar o projeto

1. Clone o repositório:  
```bash
git clone <URL_DO_REPOSITORIO>
cd <NOME_DA_PASTA>
```
2. Instale as dependências:
```bash
pip install streamlit pandas folium streamlit-folium python-dotenv mysql-connector-python
```
3. Configure o arquivo .env com as credenciais do seu banco MySQL:
```ini
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=nome_do_banco
```
4. Rode a aplicação:
```bash
streamlit run problemas_urbanos.py
```
5. Acesse no navegador pelo endereço padrão:
```arduino
http://localhost:8501
```

💡 Observação

Este projeto está em andamento e faz parte do meu aprendizado e exploração pessoal. Com o banco de dados integrado, os registros são persistentes, permitindo maior confiabilidade e futuras melhorias.
