import os
import sqlite3 as connector
from main import lista

# Identificar qual é o caminho do arquivo atual e criar o caminho para o banco de dados
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
banco_dados = os.path.join(diretorio_atual, 'banco.db')

# Conectar ao banco de dados (ou criar se não existir) e criar um cursor para executar comandos SQL
conexao = connector.connect(banco_dados)
cursor = conexao.cursor()

# Função para salvar as transações no BD
def SalvarTransacao(lista):
    cursor.execute('''CREATE TABLE IF NOT EXISTS transacoes ( 
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT NOT NULL,
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        categoria TEXT NOT NULL,
        pagamento TEXT NOT NULL
    )''')
    
    for transacao in lista:
        cursor.execute('''INSERT INTO transacoes (data, descricao, valor, categoria, pagamento) VALUES (?, ?, ?, ?, ?)''', 
        ( transacao["data"],
        transacao["descricao"],
        transacao["valor"],
        transacao["categoria"],
        transacao["pagamento"]))
    conexao.commit()

SalvarTransacao(lista)
cursor.close()
conexao.close()
print('Dados salvos com sucesso!')