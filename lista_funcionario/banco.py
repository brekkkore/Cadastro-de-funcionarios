import mysql.connector

def conectar():
    conexao = mysql.connector.connect(
        host= "localhost",
        user = "app_funcionario", 
        password= "app@funcionario2026", 
        database = "lista_funcionarios" 
    )

    return conexao

def cadastrar(nome, cargo, salario):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO produto (nome, cargo, salario) VALUES (%s, %s, %s)",
                (nome, cargo, salario)
            )

    conexao.commit() 
    cursor.close()
    conexao.close()