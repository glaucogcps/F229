import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from scipy import odr

# Para instalar bibliotecas: https://www.anaconda.com/
# Depois, no terminal do windows: pip install <nome da biblioteca>

config = {
    'axes.spines.right': False,
    'axes.spines.top': False,
    'axes.edgecolor': '.4',
    'axes.labelcolor': '.0',
    'axes.titlesize': 'medium', # ou 'medium', ou 'large'
    'axes.labelsize': 'medium', # ou 'small' ou 'medium'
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

def grafico_std(dados, col1: str, col2: str):
    ''' recebe um DataFrame (planilha) e o nome das 2 colunas (dados
        sem incerteza) '''

    # Guarda as colunas em variáveis novas
    x, y = dados[col1], dados[col2]

    # Dados pontuais no grafico
    plt.scatter(x, y, zorder=10, label='Dados Coletados')
    # plt.scatter(dados[col1], dados[col2])

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")

    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)

    # Salvando gráfico
    plt.savefig('grafico.png', dpi=200)
    plt.savefig('grafico.pdf')


def regressao_std(dados, col1: str, col2: str):
    ''' Recebe um DataFrame (planilha) e o nome das 2 colunas (dados
        sem incerteza) e implementa a regressão sem incerteza alguma.

        Ajustar a precisao da legenda no gráfico pela quantidade de significativos
        do resultado. Outras configurações de estilo também alteráveis'''

    x, y = dados[col1], dados[col2]
    plt.scatter(x, y, zorder=10, label='Dados Coletados')

    data = odr.RealData(x, y)
    odreg = odr.ODR(data, odr.models.unilinear)
    odreg.set_job(fit_type=2)
    ans = odreg.run()

    a, b = ans.beta  # y = ax + b
    da, db = ans.sd_beta  # Incertezas

    unidadeA = input("unidade coef angular: ")
    unidadeB = input("unidade coef linear: ")

    print(f'coef. angular = ({a}+-{da}) [{unidadeA}]')
    print(f'coef. linear = ({b}+-{db}) [{unidadeB}]')

    # Rótulo = 'Regressão Linear'
    # Ajustar precisao pelo numero de significativos dos coeficientes
    rotulo = f'Regressão: $y = ({a:.3f} \pm {da:.3f}) \cdot x + ({b:.3f} \pm {db:.3f})$'

    # Limites para a reta - configurações alteráveis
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

    # Salvando gráfico
    plt.savefig('grafico_reg.png', dpi=200)
    plt.savefig('grafico_reg.pdf')


def reg_inctz(dados, col1: str, inctz1: str, col2: str, inctz2: str):
    ''' Recebe um DataFrame (planilha) e o nome das 4 colunas (duas listas de dados
        seguido das respectivas incertezas) e implementa a regressão.

        Ajustar a precisão da legenda no gráfico pela quantidade de significativos
        do resultado. Outras configurações de estilo também alteráveis'''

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
    da, db = ans.sd_beta  # Incerteza

    unidadeA = input("unidade coef angular: ")
    unidadeB = input("unidade coef linear: ")
    print(f'coef. angular = ({a}+-{da}) [{unidadeA}]')
    print(f'coef. linear = ({b}+-{db}) [{unidadeB}]')

    # Rótulo = 'Regressão Linear'
    # Ajustar precisao pelo numero de significativos dos coeficientes
    rotulo = f'Regressão: $y = ({a:.3f} \pm {da:.3f}) \cdot x + ({b:.3f} \pm {db:.3f})$'

    # Limites para a reta - alterável
    X = np.linspace(0.5*min(x), 1.5*max(x), num=200)
    Y = a * X + b
    plt.plot(X, Y, color='red', alpha=0.4, label=rotulo)
    plt.legend() # Legenda no gráfico

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")
    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)

    # Salvando gráfico
    plt.savefig('grafico_dados.png', dpi=200)
    plt.savefig('grafico_dados.pdf')


# --------------------------------------------------------------------- #


# Lê os dados para fazer o MMQ.
# dados = pd.read_excel('MMQ _tubo 2_aberto_aberto.xlsx', sheet_name='Tabela')
inctz = pd.read_excel('dados.xlsx', sheet_name='aberto aberto')

# grafico_std(dados, 'n', 'f')

# Essa função faz o gráfico do MMQ sem as marcações das incertezas
# regressao_std(dados, 'x', 'y')  # Função 1)


# Essa função faz o gráfico do MMQ com as marcações das incertezas
# Foi essa que eu usei para fazer os gráficos do Experimento 1
reg_inctz(inctz, 'n', 'u_n', 'f', 'u_f') # Função 2.1)

# Se quiser inverter os eixos:
# reg_inctz(inctz, 'y', 'u_y', 'x', 'u_x') # Função 2.2)


# OBS: Cada função é um gráfico, então chama um de cada vez
