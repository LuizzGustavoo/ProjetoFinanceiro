from gui import AportesApp
from ttkbootstrap import Window

if __name__ == "__main__":
    # Cria janela com tema moderno (pode trocar o tema abaixo)
    app_window = Window(themename="darkly")  # ou 'superhero', 'cosmo', 'litera', 'morph', etc.
    app = AportesApp(app_window)
    app_window.mainloop()
