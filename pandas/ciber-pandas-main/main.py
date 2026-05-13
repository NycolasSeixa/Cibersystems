
'''
https://www.w3schools.com/python/pandas/default.asp
'''

# ___________________________________________________________________________ #

import pandas as pd

df = pd.read_csv("5. Panda/Tables/titanic.csv", sep=",")
bh = pd.read_csv("5. Panda/Tables/BostonHousing.csv", sep=",")
cm = pd.read_csv("5. Panda/Tables/Cars93_miss.csv", sep=",")

# 1. Exploração de Dados ____________________________________________________ #
'''
print(df.head(5))
print(df.tail(5))
'''

# 2. Verificação de Colunas e Tipos _________________________________________ #
'''
print(df.columns, '\n') # Nomes das Colunas
print(df.dtypes, '\n')  # Tipos de Dados
print(df.info(), '\n')  # Informações Gerais
'''

# 3. Selecionar Colunas Especificas _________________________________________ #
'''
print(df[['Name', 'Survived']]) 

print(df.loc[200:600, ['Survived']])
print(df.iloc[2:,:-1])
'''

# 4. Estatísticas Descritivas _______________________________________________ #
'''
print(df.describe())
print(df.Age.describe, '\n')

media = df.Age.mean()
print(int(media))
'''

# 5. Valores Únicos e Contagem ______________________________________________ #
'''
print(df["Embarked"].unique())

print(df.Age.value_counts())
'''

# 6. Valores Nulos __________________________________________________________ #
'''
'''
df = df.dropna(subset=['Age'])

print(df.Age.isna())

df.Age = df.Age.fillna(999)

# 7. Filtro Condicional _____________________________________________________ #
'''
df = df[df['Survived'] == 1].sort_values(by='Age')\
print(df.Age)
'''

# 8. Combinando Filtros _____________________________________________________ #
'''
filtro_primeira_classe_e_sobrevivente = (df['Pclass'] == 1) & (df['Survived'] == 1)
print(df[filtro_primeira_classe_e_sobrevivente])

filtro = (df['Pclass'] == 1) | (df['Survived'] == 1)
print(df[filtro])
'''

# 9 Filtragem Complexa _____________________________________________________ #
'''
embarque = df['Embarked'] == 'S'
classe = df['Pclass'] == 2
idade = df['Age'] == 29
nome = df['Name'].str.contains('Anne')
filtro = embarque & classe & idade & nome

print(df[filtro].loc[:, ['Survived', 'Pclass', 'Age', 'Name']])

'''