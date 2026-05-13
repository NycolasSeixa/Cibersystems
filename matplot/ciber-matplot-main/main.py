def Links():
    # PLT BAR
    '''   
    .bar(x, height, width=0.8, bottom=None, *, align='center', data=None, **kwargs)
    https://www.w3schools.com/python/matplotlib_bars.asp   
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.bar.html
    '''

    # PLT PLOT
    '''
    .plot(*args, scalex=True, scaley=True, data=None, **kwargs)
    https://www.w3schools.com/python/matplotlib_plotting.asp
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html
    '''

    # PLT PIE
    '''
    .pie(   
        x, *, explode=None, labels=None, colors=None, autopct=None, pctdistance=0.6, shadow=False,
        labeldistance=1.1, startangle=0, radius=1, counterclock=True, wedgeprops=None, textprops=None,
        center=(0, 0), frame=False, rotatelabels=False, normalize=True, hatch=None, data=None
        )
    https://www.w3schools.com/python/matplotlib_pie_charts.asp
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html
    '''

    # PLT HIST
    '''
    .hist(
        x, bins=None, *, range=None, density=False, weights=None, cumulative=False, bottom=None,
        histtype='bar', align='mid', orientation='vertical', rwidth=None, log=False, color=None,
        label=None, stacked=False, data=None, **kwargs
        )
    https://www.w3schools.com/python/matplotlib_histograms.asp
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hist.html
    '''

# ___________________________________________________________________________ #

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('6. Matplot/Tables/respiradores.csv', sep=',')
dt = pd.read_csv('6. Matplot/Tables/titanic.csv', sep=',')

x = df.MES
y = df.TOTAL

# 1. Gráfico de Barras Vertical ____________________________________________ #
'''
plt.bar(x, y, 0.9, align='center', color='purple', edgecolor='black')
plt.title('Compra de Respiradores por Mês')
plt.xticks(rotation=45)
plt.yticks(rotation=45)
plt.xlabel('Meses')
plt.ylabel('Total por mês')
plt.show()
'''

# 2. Gráfico de Barras para Soma ___________________________________________ #
'''
total_por_coluna = df.sum()[1:-1]
x = df.columns[1:-1]

plt.bar(x, total_por_coluna, 0.9, color='red', zorder=3)
plt.title('Compra de Respiradores por estado')
plt.xticks(rotation='vertical')
plt.grid(zorder=0)
plt.show()
'''

# 3. Gráfico de Barras Horizontal __________________________________________ #
'''
plt.barh(x, y, color='purple')
plt.title('Compra de Respiradores por mês')
plt.show()
'''

# 4. Gráfico de Linhas _____________________________________________________ #
'''
plt.plot(x, df.PARANA, color='purple', linewidth=3, marker='o')
plt.title('Compra de Respiradores por Estado')
plt.xticks(rotation=45)
plt.grid(linestyle='dashed')
plt.show()
'''

# 5. Gráficos de Linhas para Vários Estados ________________________________ #
'''
plt.plot(x, df.PARANA, marker='o', label='Paraná')
plt.plot(x, df['SÃO PAULO'], marker='o', label='São Paulo')
plt.plot(x, df['SANTA CATARINA'], marker='o', label='São Paulo')
plt.xticks(rotation=45)
plt.grid(linestyle='dashed')
plt.show()
'''

# 6. Subgráficos __________________________________________________________ #
'''
fig, eixo = plt.subplots(nrows=2, ncols=2, figsize=(20,20))

eixo[0][0].bar(x, y)
eixo[0][1].bar(df.columns[1:-1], df.sum()[1:-1])
eixo[1][0].scatter(df['MES'], df['PARANA'])
eixo[1][1].plot(x, df.PARANA, color='purple')

eixo[0][0].set_title('Compra de Respiradores por Mês')
eixo[0][0].set_xlabel('Meses')
eixo[0][0].set_ylabel('Total por mês')
eixo[0][0].tick_params(axis='x', labelrotation=45)

plt.get_current_fig_manager().window.state('zoomed')
plt.show()
'''

# 7. Gráfico de Pizza ____________________________________________________ #
'''
estados_sul = df.loc[:,["PARANA", "SANTA CATARINA", "RIO GRANDE DO SUL"]]

label = ['Paraná', 'Santa Catarina', 'Rio Grande do Sul']
p = estados_sul.sum()["PARANA"]
s = estados_sul.sum()["SANTA CATARINA"]
r = estados_sul.sum()["RIO GRANDE DO SUL"]

plt.pie([p, s, r], labels=label, autopct='%1.1f%%')
plt.show()
'''

# 8. Histograma __________________________________________________________ #
'''
total_por_estado = df.iloc[:,1:-1].sum()
plt.hist(total_por_estado, color='purple', bins=8)
plt.show() 
'''

# 9. Survived & Not Survived______________________________________________ #
'''
x = ['Survived','Not Survived']
y1 = dt.Survived[dt.Survived == 1].count()
y2 = dt.Survived[dt.Survived == 0].count()
plt.bar(x, [y1, y2], color='purple')
plt.title('Quantidade de Pessoas que Sobreviveram ou Não')
plt.show()
'''

# 10. Pessoas por Parentes ______________________________________________ #
''' 
print(dt)
irmaos = dt['SibSp'] >= 1
pais = dt['Parch'] >= 1
filtro = irmaos & pais

print(dt[irmaos].loc[:, ['SibSp', 'Parch']]),
'''