import pandas as pd
#Lê a planilha Excel da pasta
df = pd.read_excel('base_invest.xlsx')
#Exibe as 5 primeiras linhas
print(df.head())
#Análises estatísticas básicas nas colunas numéricas
df.sum() #soma
df.mean() #média
df.min() #mínimo
df.max() #máximo