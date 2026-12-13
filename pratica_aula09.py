#Desafio prático, limpeza da base vendas_sujas_aula09.csv
import csv, pandas as pd, numpy as np, matplotlib.pyplot as plt, re, codecs
linhas = []

with open('vendas_sujas_aula09.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6: #corrige Lucas Ferrão
            partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:], columns=linhas[0])


# Nomeia colunas (curtos, em caixa baixa, sem acentos)
df.columns = ['id_pedido', 'cliente', 'data_compra', 'valor_pago', 'categoria']

#Remove espaços com o método (.strip) e corrige escapes ''\xcr\xa3' -> 'ã
def corrigir_texto(texto):
    texto = str(texto).strip()
    # 1. Se houver escape literal \x.., converte para caracteres
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
    
    # 2. Corrige UTF-8 que foi lido como latin-1 (ex: MÃ³veis -> Móveis)
    try:
        texto = texto.encode('latin-1').decode('utf-8')
    except Exception:
        pass  # Se já estiver em UTF-8 correto, mantém como está
        
    return texto

df['cliente'] = df['cliente'].apply(corrigir_texto)
df['categoria'] = df['categoria'].apply(corrigir_texto)
#Início do tratamento dos valores
def limpar_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:
        texto = texto.replace('.','').replace(',','.')
    return texto

#errors= 'coerce' transforma qualquer texto inválido em NaN
df['valor_pago'] = pd.to_numeric(
    df['valor_pago'].apply(limpar_valor), errors='coerce'
)    
df['id_pedido'] = pd.to_numeric(df['id_pedido'],errors='coerce')

#início do tratamento das datas
df['data_compra'] = pd.to_datetime(df['data_compra'], dayfirst=True,
format='mixed', errors='coerce')
print('Datas inválidas vazias:', df['data_compra'].isna().sum())

df['data_fmt'] = df['data_compra'].dt.strftime('%d/%m/%Y')
df['data_fmt'] = df['data_fmt'].fillna('DATA INVÁLIDA')

#Média, mediana e distância
media_antes = df['valor_pago'].mean()    #Média: R$ 99.462,06 
mediana_antes = df['valor_pago'].median() #Mediana: R$ 890,00 
dist_antes = (media_antes - mediana_antes)/ mediana_antes  #Distância: 11.075,51%​

print(f'Antes -> Média: R$ {media_antes:,.2f} | Mediana: R$ {mediana_antes:,.2f}')
print(f'Distância: {dist_antes * 100:.2f}%')
df = df.drop_duplicates(
    subset=['cliente', 'data_compra', 'valor_pago', 'categoria'])
df_v_limpo = df[df['valor_pago'] < 5000].copy()

media_dps = np.mean(df_v_limpo['valor_pago']) #Média: R$ 724,36
mediana_dps = np.median(df_v_limpo['valor_pago']) #Mediana: R$ 640,00
distancia_dps = (media_dps - mediana_dps)/ mediana_dps  #Distância: 13,18%​

print(f'Depois -> Média: R$ {media_dps:,.2f} | Mediana: R$ {mediana_dps:,.2f}')
print(f'Distância: {distancia_dps * 100:.2f}%')

#Interpretando a distância
if abs(distancia_dps) <= 0.10:  # até 10%
    print('Distância até 10%. A média é confiável!')
elif abs(distancia_dps) < 0.25: # entre 10% e 25%
    print('Distância entre 10% e 25%. Influência moderada de valores extremos.')
else:                       #25% ou mais
    print('Distância de 25% ou mais. Média não confiável! Use a mediana como referência.')

# 1. Salvar CSV limpo (utf-8-sig abre perfeito no Excel!)​

df_v_limpo[['id_pedido', 'cliente', 'data_fmt', 'valor_pago', 'categoria']].to_csv(
    'vendas_limpas.csv', index=False, encoding='utf-8-sig')
# 2. Novo gráfico: barras horizontais (ótimo quando há nomes!)​

df_ord = (
    df_v_limpo.groupby('categoria', as_index=False)['valor_pago']
    .sum()
    .sort_values(by='valor_pago')
)

plt.barh(df_ord['categoria'], df_ord['valor_pago'], color='#008080')
plt.axvline(media_dps, color='#292255', linestyle='--',label=f'Média por venda: R$ {media_dps:.2f}')
plt.title('Total Pago por Categoria após Limpeza') ; plt.xlabel('Valor total pago (R$)')
plt.legend() ; plt.tight_layout() ; plt.show()
