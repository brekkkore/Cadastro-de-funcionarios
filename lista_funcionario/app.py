import streamlit as st
import banco

st.title("Lista de Funcionarios")
st.write("Cadastro de Funcionarios da Empresa")

with st.form("cadastro", clear_on_submit=True):
    nome=st.text_input("Nome do Funcionario")
    cargo=st.selectbox("Cargo", ["Analista de banco de Dados", "Contador", "Assistente de RH", "Gerente",])
    salario = st.number_input("Salário R$", min_value=0.0,step=0.50)
    enviar = st.form_submit_button("Cadastrar")

## Verificação de erro
if enviar:
    if nome == "":
        st.warning("Digite a informação Requerida")
    else:
        banco.cadastrar(nome, cargo, salario)
        st.success("Cadastrado")
