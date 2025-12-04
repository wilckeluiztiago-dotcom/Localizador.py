import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import threading

from nucleo_fisica import OperadorAlmostMathieu, calcular_lyapunov_cocycle, calcular_lyapunov_analitico
import visualizacao

class JanelaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Localização de Anderson - Autor: Luiz Tiago Wilcke")
        self.root.geometry("1200x800")
        
        visualizacao.configurar_estilo()
        
        # Variáveis de Controle
        self.var_L = tk.IntVar(value=200)
        self.var_alpha = tk.DoubleVar(value=0.61803398875) # Razão Áurea
        self.var_theta = tk.DoubleVar(value=0.0)
        self.var_lambda = tk.DoubleVar(value=0.5)
        
        self.criar_layout()
        
    def criar_layout(self):
        # Painel Lateral (Controles)
        painel_lateral = ttk.Frame(self.root, padding="10")
        painel_lateral.pack(side=tk.LEFT, fill=tk.Y)
        
        ttk.Label(painel_lateral, text="Parâmetros do Modelo", font=("Arial", 12, "bold")).pack(pady=10)
        
        # Tamanho do Sistema (L)
        ttk.Label(painel_lateral, text="Tamanho (L):").pack(anchor=tk.W)
        ttk.Entry(painel_lateral, textvariable=self.var_L).pack(fill=tk.X, pady=5)
        
        # Frequência (Alpha)
        ttk.Label(painel_lateral, text="Frequência (Alpha):").pack(anchor=tk.W)
        ttk.Entry(painel_lateral, textvariable=self.var_alpha).pack(fill=tk.X, pady=5)
        
        # Fase (Theta)
        ttk.Label(painel_lateral, text="Fase (Theta):").pack(anchor=tk.W)
        ttk.Scale(painel_lateral, from_=0, to=1, variable=self.var_theta, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        # Desordem (Lambda)
        ttk.Label(painel_lateral, text="Desordem (Lambda):").pack(anchor=tk.W)
        ttk.Scale(painel_lateral, from_=0, to=3, variable=self.var_lambda, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        ttk.Button(painel_lateral, text="Calcular Espectro", command=self.atualizar_simulacao).pack(pady=20, fill=tk.X)
        ttk.Button(painel_lateral, text="Gerar Diagrama de Fase", command=self.gerar_diagrama_fase).pack(pady=5, fill=tk.X)
        
        # Área Principal (Abas)
        notebook = ttk.Notebook(self.root)
        notebook.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Aba 1: Espectro e Autovetores
        frame_fisica = ttk.Frame(notebook)
        notebook.add(frame_fisica, text="Física")
        
        self.fig_fisica = Figure(figsize=(8, 6), dpi=100)
        self.ax_espectro = self.fig_fisica.add_subplot(211)
        self.ax_autovetor = self.fig_fisica.add_subplot(212)
        
        self.canvas_fisica = FigureCanvasTkAgg(self.fig_fisica, master=frame_fisica)
        self.canvas_fisica.draw()
        self.canvas_fisica.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        toolbar = NavigationToolbar2Tk(self.canvas_fisica, frame_fisica)
        toolbar.update()
        self.canvas_fisica.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        # Aba 2: Teoria (Renderizada com Matplotlib para LaTeX)
        frame_teoria = ttk.Frame(notebook)
        notebook.add(frame_teoria, text="Teoria (Artur Avila)")
        
        self.fig_teoria = Figure(figsize=(8, 6), dpi=100)
        self.ax_teoria = self.fig_teoria.add_subplot(111)
        self.ax_teoria.axis('off')
        
        texto_teoria = (
            r"$\bf{Modelo\ Almost\ Mathieu\ (Operador\ de\ Harper)}$" + "\n\n"
            r"O operador atua em $\ell^2(\mathbb{Z})$:" + "\n"
            r"$(H_{\lambda,\alpha,\theta} u)_n = u_{n+1} + u_{n-1} + 2\lambda \cos(2\pi(\alpha n + \theta)) u_n$" + "\n\n"
            r"$\bf{Teoria\ Global\ de\ Artur\ Avila}$" + "\n"
            r"A teoria classifica os operadores baseada no $\bf{Expoente\ de\ Lyapunov}\ L(E)$:" + "\n"
            r"$L(E) = \lim_{n\to\infty} \frac{1}{n} \int \log \|A_n(E, \theta)\| d\theta$" + "\n\n"
            r"$\bf{Regimes\ Espectrais:}$" + "\n"
            r"1. $\bf{Subcrítico}$ ($\lambda < 1$): $L(E) = 0$ para $E \in \Sigma$." + "\n"
            r"   $\rightarrow$ Espectro Absolutamente Contínuo (Estados Estendidos/Metálicos)." + "\n"
            r"2. $\bf{Supercrítico}$ ($\lambda > 1$): $L(E) > 0$." + "\n"
            r"   $\rightarrow$ Espectro Pontual Puro (Localização de Anderson)." + "\n"
            r"3. $\bf{Crítico}$ ($\lambda = 1$): Transição de Fase." + "\n"
            r"   $\rightarrow$ Espectro Singular Contínuo (Fractal)." + "\n\n"
            r"$\bf{Fórmula\ de\ Avila\ (Almost\ Mathieu):}$" + "\n"
            r"Para o operador Almost Mathieu, Avila provou que para $E$ no espectro:" + "\n"
            r"$L(E) = \max(0, \log \lambda)$" + "\n\n"
            r"Isso explica rigorosamente a transição de fase em $\lambda=1$."
        )
        
        self.ax_teoria.text(0.05, 0.95, texto_teoria, fontsize=12, va='top', ha='left')
        
        self.canvas_teoria = FigureCanvasTkAgg(self.fig_teoria, master=frame_teoria)
        self.canvas_teoria.draw()
        self.canvas_teoria.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

    def atualizar_simulacao(self):
        try:
            L = self.var_L.get()
            alpha = self.var_alpha.get()
            theta = self.var_theta.get()
            lambd = self.var_lambda.get()
            
            op = OperadorAlmostMathieu(L, alpha, theta, lambd)
            vals, vecs = op.diagonalizar()
            
            visualizacao.plotar_espectro(self.ax_espectro, vals)
            
            # Plota um autovetor típico (do meio do espectro)
            idx_meio = L // 2
            visualizacao.plotar_autovetores(self.ax_autovetor, vecs, indice=idx_meio)
            
            self.canvas_fisica.draw()
            
        except Exception as e:
            print(f"Erro na simulação: {e}")

    def gerar_diagrama_fase(self):
        # Executar em thread separada para não travar a GUI
        threading.Thread(target=self._thread_diagrama_fase).start()
        
    def _thread_diagrama_fase(self):
        L = self.var_L.get()
        alpha = self.var_alpha.get()
        theta = self.var_theta.get()
        
        lambdas = np.linspace(0, 3, 30)
        espectros = []
        
        for l in lambdas:
            op = OperadorAlmostMathieu(L, alpha, theta, l)
            vals, _ = op.diagonalizar()
            espectros.append(vals)
            
        # Atualizar GUI na thread principal (idealmente, mas matplotlib com agg backend é ok se cuidado)
        # Para simplificar, vamos plotar numa nova janela ou atualizar a atual
        # Aqui vamos atualizar o ax_espectro temporariamente para mostrar o diagrama
        
        self.ax_espectro.clear()
        visualizacao.plotar_transicao_fase(self.ax_espectro, lambdas, espectros)
        self.canvas_fisica.draw_idle()

if __name__ == "__main__":
    root = tk.Tk()
    app = JanelaPrincipal(root)
    root.mainloop()
