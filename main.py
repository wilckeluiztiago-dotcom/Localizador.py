import sys
import tkinter as tk
from interface import JanelaPrincipal

def main():
    """
    Ponto de entrada para o Simulador de Localização de Anderson.
    """
    try:
        root = tk.Tk()
        # Configuração de ícone se houver
        # root.iconbitmap('icone.ico') 
        
        app = JanelaPrincipal(root)
        
        # Inicia o loop principal da interface gráfica
        root.mainloop()
        
    except Exception as e:
        print(f"Erro fatal ao iniciar a aplicação: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
