from turtle import color
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from scipy import odr

# para instalar bibliotecas: https://www.anaconda.com/
# depois, no terminal do windows: pip install <nome da biblioteca>

config = {
    'axes.spines.right': False,
    'axes.spines.top': False,
    'axes.edgecolor': '.4',
    'axes.labelcolor': '.0',
    'axes.titlesize': 'small', # ou 'medium', ou 'large'
    'axes.labelsize': 'small',
    'figure.autolayout': True,
    'figure.figsize': (7, 5.5),
    'font.family': ['serif'],
    'font.size': 10.0,
    'grid.linestyle': '--',
    'legend.facecolor': '.9',
    'legend.frameon': True,
    'savefig.transparent': True,
    'text.color': '.0',
    'xtick.labelsize': 'small',
    'ytick.labelsize': 'small',
}

### PROCEDIMENTOS PADRÃO
plt.style.use(['seaborn-whitegrid', 'seaborn-paper', 'seaborn-muted', config])

def grafico_std(dados, col1: str, inctz1: str, col2: str, inctz2: str):
    ''' recebe um DataFrame (planilha) e o nome das 2 colunas (dados
        sem incerteza) '''
    
    # guarda as colunas em variáveis novas
    x, dx = dados[col1], dados[inctz1]
    y, dy = dados[col2], dados[inctz2]

    # dados pontuais no grafico
    plt.errorbar(
        x, y, xerr=dx, yerr=dy,
        fmt='o', elinewidth=2/3, capsize=2, capthick=2/3, color='black',
        zorder=10, label='Dados coletados'
    )
    # plt.scatter(x, y, zorder=10, label='Dados Coletados')
    plt.scatter(x, y, zorder=10, label='Dados Coletados')  # linha cheia
    # plt.scatter(dados[col1], dados[col2])

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")

    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)

    # salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

def regressao_std(dados, col1: str, col2: str):
    ''' recebe um DataFrame (planilha) e o nome das 2 colunas (dados
        sem incerteza) e implementa a regressão sem incerteza alguma
        
        Ajustar a precisao da legenda no gráfico pela quantidade de significativos
        do resultado
        Outras configurações de estilo tmb alteraveis'''
    x, y = dados[col1], dados[col2]
    plt.scatter(x, y, zorder=10, label='Dados Coletados')

    data = odr.RealData(x, y)
    odreg = odr.ODR(data, odr.models.unilinear)
    odreg.set_job(fit_type=2)
    ans = odreg.run()

    a, b = ans.beta  # y = ax + b
    da, db = ans.sd_beta  #incertezas

    unidadeA = input("unidade coef angular: ")
    unidadeB = input("unidade coef linear: ")

    print(f'coef. angular = ({a}+-{da}) [{unidadeA}]')
    print(f'coef. linear = ({b}+-{db}) [{unidadeB}]')

    # rotulo = 'Regressão Linear'
    # ajustar precisao pelo numero de significativos dos coeficientes
    rotulo = f'Regressão: $y = ({a:.1f} \pm {da:.1f}) \cdot x + ({b:.1f} \pm {db:.1f})$'
    # (essa anterior é estranha pq tá escrita em LaTex)

    # limites para a reta - configurações alteráveis
    X = np.linspace(min(x), max(x), num=200)
    Y = a * X + b
    plt.plot(X, Y, color='red', alpha=0.4, label=rotulo)
    plt.legend() # legenda no gráfico

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")

    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)
    # salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

def reg_inctz(dados, col1: str, inctz1: str, col2: str, inctz2: str):
    ''' recebe um DataFrame (planilha) e o nome das 4 colunas (duas listas de dados
        seguido das respectivas incertezas) e implementa a regressão 
        
        Ajustar a precisao da legenda no gráfico pela quantidade de significativos
        do resultado
        Outras configurações de estilo tmb alteraveis'''

    x, dx = dados[col1], dados[inctz1]
    y, dy = dados[col2], dados[inctz2]

    # Configuração alterável (estilo das barras de incerteza)
    plt.errorbar(
        x, y, xerr=dx, yerr=dy,
        fmt='o', elinewidth=2/3, capsize=2, capthick=2/3, color='black',
        zorder=10, label='Dados coletados'
    )

    data = odr.RealData(x, y, sx=dx, sy=dy)
    odreg = odr.ODR(data, odr.models.unilinear)
    ans = odreg.run()
    a, b = ans.beta  # y = ax + b
    da, db = ans.sd_beta  #incerteza

    unidadeA = input("unidade coef angular: ")
    unidadeB = input("unidade coef linear: ")
    print(f'coef. angular = ({a}+-{da}) [{unidadeA}]')
    print(f'coef. linear = ({b}+-{db}) [{unidadeB}]')

    # rotulo = 'Regressão Linear'
    # ajustar precisao pelo numero de significativos dos coeficientes
    rotulo = f'Regressão: $y = ({a:.1f} \pm {da:.1f}) \cdot x + ({b:.2f} \pm {db:.2f})$'

    # limites para a reta - altrável
    X = np.linspace( min(x), max(x), num=300)
    Y = a * X + b
    plt.plot(X, Y, color='red', alpha=0.4, label=rotulo)
    plt.legend() # legenda no gráfico

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")
    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)
    # salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

def decibel_linear(dados, refer):
    freq = dados['frequency (Hz)']
    Amp = dados['audio amplitude (a.u.)']
    A_ref = refer['audio amplitude (a.u.)']
    # dA = dAref = 10**(-16) / (2 * np.sqrt(3))

    I = 20 * np.log10(Amp / A_ref)
    # dI = (20 / np.log(10)) * np.sqrt((dA / Amp)**2 + (dAref / A_ref)**2)

    # plt.errorbar(
    #     freq, I, xerr =u_freq, yerr=dI,
    #     fmt='o', elinewidth=2/3, capsize=2, capthick=2/3,
    #     color='black', zorder=10,
    # )

    plt.plot(freq, I, zorder=10, label='Dados Coletados')
    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")
    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)
    # salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

def reg_inctz_y(dados, col1: str, col2: str, inctz2: str):
    ''' recebe um DataFrame (planilha) e o nome das 4 colunas (duas listas de dados
        seguido das respectivas incertezas) e implementa a regressão 
        
        Ajustar a precisao da legenda no gráfico pela quantidade de significativos
        do resultado
        Outras configurações de estilo tmb alteraveis'''

    x = dados[col1]
    y, dy = dados[col2], dados[inctz2]

    # Configuração alterável (estilo das barras de incerteza)
    plt.errorbar(
        x, y, xerr=0,yerr=dy,
        fmt='o', elinewidth=2/3, capsize=2, capthick=2/3, color='black',
        zorder=10, label='Dados coletados'
    )

    data = odr.RealData(x, y, sy=dy)
    odreg = odr.ODR(data, odr.models.unilinear)
    ans = odreg.run()
    a, b = ans.beta  # y = ax + b
    da, db = ans.sd_beta  #incerteza

    unidadeA = input("unidade coef angular: ")
    unidadeB = input("unidade coef linear: ")
    print(f'coef. angular = ({a}+-{da}) [{unidadeA}]')
    print(f'coef. linear = ({b}+-{db}) [{unidadeB}]')

    # rotulo = 'Regressão Linear'
    # ajustar precisao pelo numero de significativos dos coeficientes
    rotulo = f'Regressão: $y = ({a:.1f} \pm {da:.1f}) \cdot x + ({b:.4f} \pm {db:.4f})$'

    # limites para a reta - altrável
    X = np.linspace(min(x), max(x), num=300)
    Y = a * X + b
    plt.plot(X, Y, color='red', alpha=0.4, label=rotulo)
    plt.legend() # legenda no gráfico

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")
    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)
    # salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

# --------------------------------------------------------------------- #
# dados = pd.read_csv('dados.csv', decimal = ',')
dados = pd.read_excel('exp5.xlsx', sheet_name='MMQ lin')
# ref = pd.read_excel('garrafa ruido.xlsx', sheet_name='Acoustic Resonance 2')



# grafico_std(dados, 'Concentração (v/v)', 'u conc', 'raio medio (m)', 'inctz raio (m)')
# reg_inctz(dados, 'Concentração (v/v)', 'u conc', 'raio medio (m)', 'inctz raio (m)')
# grafico_std(dados, 'ln conc', 'u (ln conc)', 'ln raio', 'u (ln raio)')
reg_inctz(dados, 'ln conc', 'u (ln conc)', 'ln raio', 'u (ln raio)')
