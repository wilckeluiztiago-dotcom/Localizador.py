import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np

def configurar_estilo():
    """Configura o estilo global dos gráficos."""
    plt.style.use('dark_background')
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['axes.grid'] = True
    plt.rcParams['grid.alpha'] = 0.3

def plotar_espectro(ax, autovalores):
    """Plota a densidade de estados ou os níveis de energia."""
    ax.clear()
    ax.hist(autovalores, bins=50, color='cyan', alpha=0.7, density=True)
    ax.set_title("Densidade de Estados (DOS)")
    ax.set_xlabel("Energia (E)")
    ax.set_ylabel("Densidade")

def plotar_autovetores(ax, autovetores, indice=None):
    """
    Plota o quadrado da amplitude dos autovetores (probabilidade).
    Se indice for None, plota uma média ou sobreposição.
    """
    ax.clear()
    L = autovetores.shape[0]
    x = np.arange(L)
    
    if indice is not None:
        psi = autovetores[:, indice]
        prob = np.abs(psi)**2
        ax.plot(x, prob, color='lime', lw=1)
        ax.fill_between(x, prob, color='lime', alpha=0.3)
        ax.set_title(f"Autovetor #{indice} (E = {indice})") # Simplificação
    else:
        # Plota IPR ou média
        pass
    
    ax.set_xlabel("Sítio (n)")
    ax.set_ylabel("|psi_n|^2")

def plotar_transicao_fase(ax, lista_lambdas, lista_espectros):
    """
    Plota o espectro em função de lambda (Diagrama de Hofstadter 'slice').
    """
    ax.clear()
    for l, espectro in zip(lista_lambdas, lista_espectros):
        x = np.full_like(espectro, l)
        ax.scatter(x, espectro, s=0.5, c='white', alpha=0.5)
        
    ax.set_title("Espectro vs Desordem (Transição Metal-Isolante)")
    ax.set_xlabel("Lambda")
    ax.set_ylabel("Energia (E)")

def plotar_lyapunov(ax, energias, expoentes):
    """Plota o expoente de Lyapunov em função da energia."""
    ax.clear()
    ax.plot(energias, expoentes, color='magenta', lw=2)
    ax.set_title("Expoente de Lyapunov L(E)")
    ax.set_xlabel("Energia (E)")
    ax.set_ylabel("L(E)")
