'''
Programa para descargar videos youtube - GUI
'''

import os
import threading
from paquetes.windows import VentanaPrincipal
from paquetes.widgets import crear_widgets

def main() -> None:
    config = {
        'tema' : 'superhero',
        'titulo' : 'Aplicación para descargar videos desde Youtube',
        'geometria': '',
    }
    
    win = VentanaPrincipal(config)
    crear_widgets(win)
    win.mainloop()

if __name__ == '__main__':
    main()