import pandas as pd

#Carregamento de dados 
dados = pd.read_csv(
    r'C:\Users\conne\Desktop\projeto-analise-crimes\dados\crimes_violentos_2025.csv', sep =';'
) 
#Carregamento agrupado 
crimes_por_mes = (dados.groupby('mes')['registros'].sum().sort_values(ascending=False))
 
print(crimes_por_mes)
