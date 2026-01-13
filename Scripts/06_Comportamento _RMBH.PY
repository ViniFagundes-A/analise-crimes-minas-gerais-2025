import pandas as pd 

#Carregamento de dados 
dados = pd.read_csv (
    r'C:\Users\conne\Desktop\projeto-analise-crimes\dados\crimes_violentos_2025.csv', sep =';' )
#Tratamento de dados 
dados ['rmbh'] = dados ['rmbh'].str.strip().str.upper()

#Dados agrupados 
perfil = (dados.groupby(['rmbh','natureza'])['registros'].sum().sort_values(ascending=False)) 

porcentual = (
    dados.groupby(['rmbh','natureza'])['registros'].sum().groupby(level=0).apply(lambda x:x/x.sum()*100))


print(porcentual)

