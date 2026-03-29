from fileinput import filename
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
import math as m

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
    'figure.figsize': (5.5, 4.5),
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
    plt.plot(x, y, zorder=10, label='Dados Coletados')  # linha cheia
    # plt.scatter(dados[col1], dados[col2])

    eixoX = input("legenda eixo x: ")
    eixoY = input("legenda eixo y: ")
    titulo = input("titulo: ")

    plt.xlabel(eixoX)
    plt.ylabel(eixoY)
    plt.title(titulo)

    # def p_simples(w):                            
    # # return 2*(m.pi)*(m.sqrt(w))/(m.sqrt(10.3))
    #     return 2*(m.pi)*((w/9.73)**(1/2))

    # def p_fisico(w):                            
    #     return 2*(m.pi)*(m.sqrt(w))/(m.sqrt(10.3))
    #     return 2*(m.pi)*(((w+(0.08877968986954918**2)/w)/9.73)**(1/2))

    x = np.linspace(0, 0.3, 100)    # Dimensões da curva
    # y = p_simples(x)
    # z = p_fisico(x)

    # plt.plot(x, y)                  # Gráfico de linha
    # plt.plot(x, y, 'o')           # gráfico com pontos
    # plt.plot(x, z, color = "red")


    # Salvando gráfico
    file_name = input("Qual o nome do arquivo? ")
    file_name1 = f'{file_name}.png'
    file_name2 = f'{file_name}.pdf'
    plt.savefig(file_name1, dpi=200)
    plt.savefig(file_name2)

def inutil(L, D, ind):
    v = 340.82
    inf = v / 10000
    sup = v / 100

    def tubo(lamb):
        return lamb / L
    def garrafa(lamb):
        return lamb / D
        
    if ind == 1:
        lamb = np.linspace(inf, sup, 100)
        y = tubo(lamb)

        plt.xlabel(f'Frequência (Hz)')
        plt.ylabel(f'$ \lambda / L$')
        plt.title(f'$ \lambda / L$ em função da frequência')
        plt.plot(lamb, y)
        filename = 'lambda_L.pdf'
        plt.savefig(filename)

    if ind == 2:
        z = garrafa(lamb)
        plt.xlabel(f'Frequência (Hz)')
        plt.ylabel(f'$ \lambda / D$')
        plt.title(f'$ \lambda / D$ em função da frequência (Garrafa 1)')
        plt.plot(lamb, z)
        filename = 'lambda_D.pdf'
        plt.savefig(filename)







# --------------------------------------------------------------------- #


# dados = pd.read_excel('garrafa ruido.xlsx', sheet_name='Acoustic Resonance')

# grafico_std(dados, 'frequency (Hz)', 'audio amplitude (a.u.)')
inutil(0.4950, 0.01970)