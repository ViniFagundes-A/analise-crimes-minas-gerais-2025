
import pandas as pd 

#Carregamento de dados 
dados = pd.read_csv ( 
    r'C:\Users\conne\Desktop\projeto-analise-crimes\dados\crimes_violentos_2025.csv', sep =';')
#Carregamento agrupado 
Crimes_municipio = (dados.groupby('municipio')['registros'].sum().sort_values(ascending=False).head(10))

print(Crimes_municipio)
