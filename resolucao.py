import pandas as pd

# DataFrames: Lendo Planilhas do Excel

df = pd.read_excel('base_invest.xlsx') # Lê a planilha Excel da Pasta

print(df.head()) # Exibe as 5 primeiras linhas

# Abrir planilhas específicas
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

print(df_transacoes.head())
print(df_ativo.head())

#Perguntas da análise:
#1. Quais as máximas e mínimas de operação de compra e venda das transações:
#2. Qual CNPJ tem o ativo de maior valor?
#3. Qual o valor total de transações de cada participante?

# 1. Filtrar o Dataframe pela coluna operações

df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

#2. Encontrar o preço máximo e mínimo em cada operação:
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()

print("=== Resposta pergunta 1 ===")

print(f"O valor máximo de compra é R$: {max_compra_preco:.2f}")
print(f"O valor mínimo de compra é R$: {min_compra_preco:.2f}")
print(f"O valor máximo de venda é R$: {max_venda_preco:.2f}")
print(f"O valor mínimo de venda é R$: {min_venda_preco:.2f}")

#3. Calcular o valor de cada transação (Quantidade * Preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

# Agrupar por 'id_ativo' e somar o 'valor_total'
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

# Encontrar o 'id_ativo' com o maior valor total utilizando(.idxmax())
id_ativo_maior_valor = valor_por_ativo.idxmax()
print("=== Resposta da pergunta 2 parte 1 ===")
print(f"Ativo de maior valor: {id_ativo_maior_valor}")

#3.2 Pergunta 2 (agora buscando pelo CNPJ)
#Filtrar df_ativo pelo id campeão
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]
print("=== Resposta da pergunta 2 parte 2 ===")
print(f"O CNPJ que tem o ativo de maior valor é: {cnpj_maior_valor}")

#Use .groupby() em 'id_participante' e depois .sum() na coluna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
print("=== Resposta da pergunta 3 ===")
print(valor_por_participante)