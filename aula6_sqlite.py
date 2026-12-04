import sqlite3
import pandas as pd

# Conecta ao banco de dados (ou criar automaticamente, se não existir):
conexao = sqlite3.connect('vendas_online.db')

# Abre o arquivo CSV:
df = pd.read_csv('vendas_produtos.csv')

# Pega o arquivo CVS e armazena na tabela 'produtos' no bd:
df.to_sql('produtos', conexao, if_exists='replace', index=False)

