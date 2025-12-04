from PyQt5 import QtWidgets,uic
from load.load_ventana_modelos_basicos import Load_ventana_modelos_basicos
from load.load_ventana_modelos_langchain import Load_ventana_modelos_langchain

class Load_ventana_menu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        #Cargar la interfaz ui
        uic.loadUi("interfaces/ventana_menu.ui",self)
        #Maximizar la ventana
        self.showMaximized()

        #Crear lals conexiones para los evenntos sdel menu
        self.actionBasicos.triggered.connect(self.abrirVentanaBasicos)
        self.actionLangChain.triggered.connect(self.abrirVentanaLangchain)
        self.actionSalir.triggered.connect(self.cerrarVentana)
    def abrirVentanaBasicos(self):
        self.basicos=Load_ventana_modelos_basicos()
        self.basicos.exec()

    def abrirVentanaLangchain(self):
        self.langchain=Load_ventana_modelos_langchain()
        self.langchain.exec()

    def cerrarVentana(self):
        self.close()

