import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from scipy.optimize import curve_fit

def fit_function(V, T0, p1, p2, p3, p4, q1, q2, q3):
    return T0 + (p1 * V + p2 * (V**2) + p3 * (V**3) + p4 * (V**4)) / ( 1 + q1 * V + q2 * (V**2) + q3 * (V**3))

def expo(X, a, lambd):
    return a*np.exp(lambd*X)

def ajuste(func, dados, col1: str, inctz1: str, col2: str, inctz2: str ):
    x, dx = dados[col1], dados[inctz1]
    y, dy = dados[col2], dados[inctz2]

    plt.errorbar(
        x, y, xerr=dx, yerr=dy,
        fmt='o', elinewidth=2/3, capsize=2, capthick=2/3, color='black',
        zorder=10, label='Dados coletados'
    )

    popt, pcov = curve_fit(func, x, y, sigma=dy)

    print(f"popt {popt}")
    print(f"pcov {pcov}")

    y_fit = func(x, *popt)
    yerr_fit = pcov

    X = np.linspace(min(x), max(x), num = 300)
    Y = func(X, *popt)
    plt.plot(X, Y, color='red', alpha=0.4)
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






dados = pd.read_excel('exp4.xlsx', sheet_name='calibracao')
ajuste(fit_function, dados, 'delta V', 'uV', 'T', 'uT')