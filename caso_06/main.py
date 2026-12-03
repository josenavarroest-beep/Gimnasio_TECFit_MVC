import sys
from PySide6.QtWidgets import QApplication
from modelo import Gimnasio
from vista import VistaGimnasio
from controlador import ControladorGimnasio

app = QApplication(sys.argv)
modelo = Gimnasio()
vista = VistaGimnasio()
controlador = ControladorGimnasio(modelo, vista)
vista.ui.show()
sys.exit(app.exec())