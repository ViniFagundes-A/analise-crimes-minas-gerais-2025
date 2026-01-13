
import pandas as pd 
#Carregamento de dados 

dados = pd.read_csv ( 
    r'C:\Users\conne\Desktop\projeto-analise-crimes\dados\crimes_violentos_2025.csv', sep =';') 

# Analise : Tipos de crimes existentes 
tipos_de_crimes = (dados.groupby('natureza')['registros'].sum().sort_values(ascending=False))

#Pagando apenas o nome 
apenas_nomes = tipos_de_crimes.index.tolist()

# Criando o Datadrame(lista ou coluna) 
df_crimes = pd.DataFrame(apenas_nomes , columns =['Natuzera']) 


print(df_crimes)
