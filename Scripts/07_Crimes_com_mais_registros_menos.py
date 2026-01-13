import pandas as pd 

#Carregamento de dados 
dados = pd.read_csv (
    r'C:\Users\conne\Desktop\projeto-analise-crimes\dados\crimes_violentos_2025.csv', sep =';')

#Carregamento agrupado 
crimes_por_tipo = (dados.groupby('natureza')['registros'].sum())

crimes_mais = crimes_por_tipo.idxmax()
total_mais= crimes_por_tipo.max() 

# Mostra resultado 
print(f'O crime com mais casos sao :   {crimes_mais} ({total_mais} registros)') 

crimes_menos = crimes_por_tipo.idxmin()
total_menos = crimes_por_tipo.min()

#Mostra resultado
print(f'O crime com menos registro foi : {crimes_menos} ({total_menos} registros)')




