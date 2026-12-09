import sqlite3
import pandas as pd

#1. Conecta (ou cria) o banco local vendas_online.db
conexao = sqlite3.connect('vendas_online.db')

#2. Lê os cvs e salva como tabela no SQLite
pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace', index=False)

print("Banco atualizado com clientes, pedidos e produtos.")

query = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM clientes c
    JOIN pedidos p ON c.id_cliente = p.id_cliente
'''

df_resultado = pd.read_sql_query(query,conexao)
print("\nRelatório do Banco SQL")
print(df_resultado.head())
#Saída esperada: 0: Ana Silva | 2024-01-10 | 1250.00


#1. Clientes vem do banco SQLite | Pedidos vem direto do CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')
#2. Unindo os dois DataFrames pela coluna em comum 'id_cliente'
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatório com merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

# Bônus Leve: Juntando 3 Tabelas!
# A tabela pedidos tem id_cliente E id_produto. Podemos ligar as 3 juntas!
# Ligar as tabelas clientes, produtos e pedidos
# Jeito mais curto:
df_produtos = pd.read_csv('vendas_produtos.csv') # ou pd.read_sql_query('SELECT * FROM produtos)
#2º merge: resultado anterior + produtos
df_unido = pd.merge(df_unido, df_produtos, on='id_produto', how='inner', suffixes=('_cliente', '_produto'))
# Jeito mais fácil:
query_3_tabelas = '''
    SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
    FROM pedidos p
    Join clientes c ON p.id_cliente = c.id_cliente
    Join produtos pr ON p.id_produto = pr.id_produto
    LIMIT 5;
'''

df_3_tabelas = pd.read_sql_query(query_3_tabelas,conexao)    
print("\nRelatório 3 Tabelas (SQLite):")
print(df_3_tabelas)
#Resultado real: Ana Silva -> Smartphone Z(R$ 1.250) | Eva Souza -> Notebook Pro (R$ 4.500)

#Desafio 1

#Desafio 2

#Desafio3
#Faturamento por categoria
query_faturamento = '''
    SELECT pr.categoria SUM(p.valor_total) AS faturamento
    FROM pedidos p
    JOIN produtos pr ON p._id_produto = pr.id_produto
    GROUP BY pr. categoria
    ORDER BY faturamento DESC;
'''
df_faturamento_categoria = pd.read_sql_query(query_faturamento, conexao)
print("\nResultado de faturamento por categoria:")
print(df_faturamento_categoria)

