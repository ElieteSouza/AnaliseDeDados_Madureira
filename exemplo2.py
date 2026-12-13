#Manipulando séries e consultas
import pandas as pd

notas = pd.Series([9.5, 8.0, 7.5, 9.0], index=['João', 'Maria', 'Pedro', 'Ana'])
#Consultas específicas na nossa Series:
#Acessando a nota de Maria pelo rótulo
print(notas['Maria'])
#Acessando a nota de Pedro pela posição
print(notas[2])
#Calculando a média das notas
print(notas.mean())
#Filtrando notas maiores que 8
print(notas[notas > 8])
#Estatísticas descritivas das notas
print(notas.describe())
#Operações Aritméticas e Entre Séries
#Aumentar todas as notas em 10% de uma só vez:
notas_ajustadas = notas * 1.10
print(notas_ajustadas)
#Comparar com uma segunda Series (Exame Final):
notas_exame_final = pd.Series([10.0, 7.5, 8.0, 9.5], index=['João', 'Maria', 'Pedro', 'Ana'])
diferenca = notas_exame_final -notas_ajustadas
print(diferenca)