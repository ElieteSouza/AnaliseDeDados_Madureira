#Lendo uma aba específica
import pandas as pd
#carregando as abas 'transacoes' e 'ativo' para o nosso script
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name= 'Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name= 'Ativo')