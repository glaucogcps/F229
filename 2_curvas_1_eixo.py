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
    'figure.figsize': (6.5, 5.5),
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

def grafico_std(dados, col1: str, col2: str, col3: str):
    ''' recebe um DataFrame (planilha) e o nome das 2 colunas (dados
        sem incerteza) '''

    # Guarda as colunas em variáveis novas
    x, y1, y2 = dados[col1], dados[col2], dados[col3]


    # criação dos eixos
    eixo_esq = plt.subplot()
    eixo_dir = eixo_esq.twinx()

    # desenho e formatações do eixo esquerdo
    eixo_esq.plot(x, y1, color='red', alpha=0.6, label='Amplitude')
    eixo_esq.set_ylabel('Amplitude [$u.a.$]')
    eixo_esq.grid(False)

    # mesmo para o eixo direito
    eixo_dir.plot(x, y2, color='blue', alpha=0.6, label='Nível Sonoro')
    eixo_dir.set_ylabel('Nível Sonoro [$dB$]')
    eixo_dir.grid(False)

    # título r rótulo do eixo compartilhado
    titulo = input("titulo ")
    eixo_esq.set_title(titulo)
    # eixo_esq.set_title('Experimento ...')       # <--------------------------
    eixo_esq.set_xlabel('Frequência [$Hz$]')
    # coluna do eixo da direita
    eixo_dir.spines['right'].set_visible(True)
    # e tira a coluna sobreposta
    eixo_dir.spines['left'].set_visible(False)

    # cores das colunas dos eixos
    eixo_esq.spines['left'].set_color('red')
    eixo_esq.spines['left'].set_alpha(0.6)
    eixo_dir.spines['right'].set_color('blue')
    eixo_dir.spines['right'].set_alpha(0.6)

    arquivo = input("nome arquivo ")
    plt.savefig(f'{arquivo}.png', dpi=200)      # <--------------------------
    plt.savefig(f'{arquivo}.pdf')               # <--------------------------

    # -- salva a figura -- #


dados = pd.read_excel('tubo aberto fechado.xlsx', sheet_name='Acoustic Resonance')      # <--------------------------

grafico_std(dados, 'frequency (Hz)', 'audio amplitude (a.u.)', 'NS (dB)')


# As setinhas são indicações de coisas que podem ser colocadas na forma de input.