# load_ventana_modelos_basicos.py
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtCore import QPropertyAnimation
from gemini import generar_respuesta
from gemini_historial import generar_respuesta_historial
from groq_chat import generar_respuesta_chat  # ✅ Importamos el modelo Chat (Groq)

class Load_ventana_modelos_basicos(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaces/ventana_modelos_basicos.ui", self)
        self.show()

        # Inicializar posición del clic para evitar error
        self.clickPosition = None

        # Configurar ventana
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        # Conectar botones principales
        self.boton_salir.clicked.connect(lambda: self.close())
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu.clicked.connect(self.mover_menu)

        # Cambiar páginas del menú lateral
        self.boton_basico.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_basicos))
        self.boton_historial.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_historial))
        self.boton_chat.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_chat))

        # Conectar botones de los modelos
        self.pushButton_Respuestabasico.clicked.connect(self.responder_basico)
        self.pushButton_Respuestahistorial.clicked.connect(self.responder_historial)
        self.pushButton_Respuestachat.clicked.connect(self.responder_chat) 

    # === Modelo Básico ===
    def responder_basico(self):
        texto_usuario = self.lineEdit.text().strip()
        if not texto_usuario:
            self.textEdit.setPlainText("⚠️ Escribe algo antes de enviar.")
            return
        self.textEdit.setPlainText("🤖 Pensando...\n")
        QtWidgets.QApplication.processEvents()
        respuesta = generar_respuesta(texto_usuario)
        self.textEdit.setPlainText(respuesta)

    # === Modelo con Historial ===
    def responder_historial(self):
        texto_usuario = self.lineEdit_2.text().strip()
        if not texto_usuario:
            self.textEdit_2.setPlainText("⚠️ Escribe algo antes de enviar.")
            return
        self.textEdit_2.setPlainText("🤖 Pensando...\n")
        QtWidgets.QApplication.processEvents()
        respuesta = generar_respuesta_historial(texto_usuario)
        self.textEdit_2.setPlainText(respuesta)

    # === Modelo Chat (Groq) ===
    def responder_chat(self):
        texto_usuario = self.lineEdit_3.text().strip()
        if not texto_usuario:
            self.textEdit_3.setPlainText("⚠️ Escribe algo antes de enviar.")
            return
        self.textEdit_3.setPlainText("🤖 Pensando...\n")
        QtWidgets.QApplication.processEvents()
        respuesta = generar_respuesta_chat(texto_usuario)
        self.textEdit_3.setPlainText(respuesta)

    # === Movimiento de ventana ===
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()  # Se define al presionar

    def mover_ventana(self, event):
        if event.buttons() == QtCore.Qt.LeftButton and self.clickPosition is not None:
            self.move(self.pos() + event.globalPos() - self.clickPosition)
            self.clickPosition = event.globalPos()
            event.accept()

    # === Animación del menú lateral ===
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width==0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()
