
from pypdf import PdfReader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from PyQt5.QtWidgets import QFileDialog
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtCore import QPropertyAnimation
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import os, json
import logging
import os

from groq import Groq


    # ────────────────────────────────────────────────
    # Cargar variables de entorno (opcional)
    # ────────────────────────────────────────────────
load_dotenv()

    # Pega tu API KEY aquí si NO usas archivo .env
API_KEY_GROQ = os.getenv("GROQ_API_KEY")

client = Groq(api_key=API_KEY_GROQ)





from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


from langchain.text_splitter import RecursiveCharacterTextSplitter


class Load_ventana_modelos_langchain(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaces/ventana_modelos_langchain.ui", self)
        self.show()

        # === Ventana ===
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        # Eventos
        self.boton_salir.clicked.connect(lambda: self.close())
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu.clicked.connect(self.mover_menu)

        # Páginas laterales
        self.boton_Langchain1.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain1))
        self.boton_Langchain2.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain2))
        self.boton_Langchain3.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain3))
        self.boton_Langchain4.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain4))
        self.boton_Langchain5.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain5))
        self.boton_Langchain6.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain6))
        self.boton_Langchain7.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain7))
        self.boton_Langchain8.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Langchain8))
        self.pushButton_cargarPDF.clicked.connect(self.cargar_pdf_modelo8)


        # Botones ejecutar
        self.pushButton_langchain1.clicked.connect(self.responder_langchain)
        self.pushButton_langchain2.clicked.connect(self.responder_langchain2)
        self.pushButton_langchain3.clicked.connect(self.responder_langchain3)
        self.pushButton_langchain4.clicked.connect(self.responder_langchain4)
        self.pushButton_langchain5.clicked.connect(self.responder_langchain5)
        self.pushButton_langchain6.clicked.connect(self.responder_langchain6)  
        self.pushButton_langchain7.clicked.connect(self.responder_langchain7) 
        self.pushButton_langchain8.clicked.connect(self.responder_sin_vectorstore) 

        # Inicializar modelos
        self.configurar_modelo()
        self.configurar_modelo2()
        self.configurar_modelo3()
        self.configurar_modelo4()
        self.configurar_modelo5()
        self.configurar_modelo6()
        self.configurar_modelo7() 
        self.configurar_modelo8()   

    # ============================================
    # === MODELO 1: EXPLICACIÓN ==================
    # ============================================
    def configurar_modelo(self):
        # Silenciar logs molestos
        os.environ["GRPC_VERBOSITY"] = "NONE"
        os.environ["GRPC_CPP_VERBOSITY"] = "NONE"
        logging.getLogger("absl").setLevel(logging.ERROR)
        logging.getLogger("grpc").setLevel(logging.ERROR)

        # Cargar API KEY
        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        # Modelo
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

        # Prompt que combina las dos entradas
        self.prompt = PromptTemplate.from_template(
            "{instruccion} sobre {tema}"
        )

        # Cadena
        self.chain = self.prompt | self.llm


    def responder_langchain(self):
        try:
            instruccion = self.lineEdit.text().strip()
            tema = self.lineEdit_6.text().strip()

            if instruccion == "" or tema == "":
                self.textEdit_langchain1.setPlainText("⚠ Escribe ambos textos primero.")
                return

            self.textEdit_langchain1.setPlainText("🤖 Analizando...\n")
            QtWidgets.QApplication.processEvents()

            # Ejecutar cadena con los 2 valores
            respuesta = self.chain.invoke({
                "instruccion": instruccion,
                "tema": tema
            })

            final = respuesta.content if hasattr(respuesta, "content") else str(respuesta)

            self.textEdit_langchain1.setPlainText(final.strip())

        except Exception as e:
            self.textEdit_langchain1.setPlainText(f"❌ Error:\n{e}")

    # ============================================
    # === MODELO 2: =========
    # ============================================
    def configurar_modelo2(self):
    # Modelo de Gemini
        self.llm2 = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7
        )

        # Primer prompt (lo escribe el usuario en lineEdit_2)
        self.prompt_uno = PromptTemplate.from_template(
            "{input1}"
        )

        # Segundo prompt (lo escribe el usuario en lineEdit_4)
        self.prompt_dos = PromptTemplate.from_template(
            "{input2}\n\nCon base en lo anterior, transforma o adapta la respuesta del primer prompt siguiendo estas instrucciones."
        )

        # Cadenas
        self.chain_uno = self.prompt_uno | self.llm2
        self.chain_dos = self.prompt_dos | self.llm2


    def responder_langchain2(self):
        try:
            texto1 = self.lineEdit_2.text().strip()   # Primer prompt
            texto2 = self.lineEdit_4.text().strip()   # Segundo prompt

            if texto1 == "":
                self.textEdit_2.setPlainText("⚠ Escribe el primer prompt.")
                return

            if texto2 == "":
                self.textEdit_2.setPlainText("⚠ Escribe el segundo prompt.")
                return

            self.textEdit_2.setPlainText("🤖 Procesando...\n")
            QtWidgets.QApplication.processEvents()

            # Ejecuta primer prompt
            respuesta1 = self.chain_uno.invoke({"input1": texto1})
            contenido1 = respuesta1.content if hasattr(respuesta1, "content") else str(respuesta1)

            # Ejecuta segundo prompt usando la respuesta del primero
            respuesta_final = self.chain_dos.invoke({
                "input2": f"Texto original: {contenido1}\n\nInstrucciones: {texto2}"
            })

            final = respuesta_final.content if hasattr(respuesta_final, "content") else str(respuesta_final)

            self.textEdit_2.setPlainText(final.strip())

        except Exception as e:
            self.textEdit_2.setPlainText(f"❌ Error:\n{e}")


    # ============================================
    # === MODELO 3:  =========
    # ============================================
    def configurar_modelo3(self):
        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        self.llm3 = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

        self.prompt3_resumen = PromptTemplate.from_template(
            "Con este texto: {input}"
        )
        self.prompt3_traduccion = PromptTemplate.from_template(
            "Da la siguiente instruccion: {input}"
        )

        self.chain3 = (
            self.prompt3_resumen
            | self.llm3
            | self.prompt3_traduccion
            | self.llm3
        )

    def responder_langchain3(self):
        try:
            texto = self.lineEdit_3.text().strip()

            if texto == "":
                self.textEdit_3.setPlainText("⚠ Escribe un texto primero.")
                return

            self.textEdit_3.setPlainText("🤖 Procesando...\n")
            QtWidgets.QApplication.processEvents()

            resultado = self.chain3.invoke(texto)
            final = resultado.content if hasattr(resultado, "content") else str(resultado)

            self.textEdit_3.setPlainText(final.strip())

        except Exception as e:
            self.textEdit_3.setPlainText(f"❌ Error:\n{e}")

    # ============================================
    # === MODELO 4: RESUMEN UNA ORACIÓN ==========
    # ============================================
    def configurar_modelo4(self):
        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        self.llm4 = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

        # Primer prompt (ya existente)
        self.prompt4_a = PromptTemplate.from_template(
            "Resume el siguiente texto en una sola oración clara y concisa:\n\n{input}"
        )

        # Segundo prompt NUEVO (lineEdit_10)
        self.prompt4_b = PromptTemplate.from_template(
            "Además, toma en cuenta esta instrucción adicional para mejorar el resumen:\n\n{extra}"
        )

        # Combinar ambos prompts
        self.prompt4 = ChatPromptTemplate.from_messages([
            ("user", "{input}"),
            ("user", "{extra}")
        ])

        self.parser4 = StrOutputParser()

        # Cadena combinada
        self.chain4 = self.prompt4 | self.llm4 | self.parser4


    def responder_langchain4(self):
        try:
            texto = self.lineEdit_7.text().strip()
            extra = self.lineEdit_10.text().strip()  # ← segundo prompt

            if texto == "":
                self.textEdit_6.setPlainText("⚠ Escribe un texto primero.")
                return

            if extra == "":
                extra = "No hay instrucciones adicionales."

            self.textEdit_6.setPlainText("🤖 Generando resumen...\n")
            QtWidgets.QApplication.processEvents()

            # Enviar ambos prompts al modelo
            resultado = self.chain4.invoke({
                "input": texto,
                "extra": extra
            })

            self.textEdit_6.setPlainText(resultado.strip()) 

        except Exception as e:
            self.textEdit_6.setPlainText(f"❌ Error:\n{e}")

        # ============================================
    # === MODELO 5: RESUMEN + ESTILO + TRADUCCIÓN (3 campos) ===
    # ============================================
    def configurar_modelo5(self):
        from langchain_google_genai import ChatGoogleGenerativeAI
        from langchain.prompts import PromptTemplate
        from langchain.schema.output_parser import StrOutputParser
        import os
        from dotenv import load_dotenv

        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        # Modelo actualizado 2025
        self.llm5 = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7
        )

        # Plantilla con 3 variables
        prompt_resumen = PromptTemplate.from_template("""
Eres un asistente experto en comunicación clara.

Tu tarea es tomar el texto principal y transformarlo siguiendo exactamente estas dos instrucciones:

1. Adaptarlo al público y realliza la instruccion indicada.
2. Entregarlo finalmente con la ultima instruccion que te den.

Texto principal:
{texto}

instrucion dada:
{estilo}

ultima intruccion dada:
{idioma}

Respuesta final (sin explicaciones extras, solo el texto ya adaptado y traducido):
""")

        self.chain5 = prompt_resumen | self.llm5 | StrOutputParser()


    def responder_langchain5(self):
        try:
            texto  = self.lineEdit_8.text().strip()   # 1er campo
            estilo = self.lineEdit_11.text().strip()  # 2do campo
            idioma = self.lineEdit_12.text().strip()  # 3er campo (NUEVO)

            if not texto:
                self.textEdit_7.setPlainText("Escribe el texto principal.")
                return

            # Valores por defecto bonitos si el usuario deja vacío
            if not estilo:
                estilo = "en lenguaje natural y claro"
            if not idioma:
                idioma = "español"

            self.textEdit_7.setPlainText("Procesando con Gemini 2.5 Flash...")
            QtWidgets.QApplication.processEvents()

            resultado = self.chain5.invoke({
                "texto": texto,
                "estilo": estilo,
                "idioma": idioma
            })

            self.textEdit_7.setPlainText(resultado.strip())

        except Exception as e:
            self.textEdit_7.setPlainText(f"Error:\n{e}")

    # ============================================
    # === MODELO 6: CONVERSACIÓN CON MEMORIA =====
    # ============================================
    def configurar_modelo6(self):

        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        self.llm6 = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

        # PROMPT con historial
        self.prompt6 = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente útil y recuerdas TODA la conversación previa."),
            ("placeholder", "{history}"),
            ("human", "{input}")
        ])

        # Memoria persistente durante toda la sesión
        self.memory6 = ConversationBufferMemory(return_messages=True)

        # Cadena tipo runnable
        self.chain6 = self.prompt6 | self.llm6

    def responder_langchain6(self):
        try:
            texto = self.lineEdit_9.text().strip()

            if texto == "":
                self.textEdit_8.setPlainText("⚠ Escribe algo primero.")
                return

            self.textEdit_8.setPlainText("🤖 Pensando...\n")
            QtWidgets.QApplication.processEvents()

            # Cargar historial previo
            history = self.memory6.load_memory_variables({}).get("history", [])

            # Ejecutar modelo
            respuesta = self.chain6.invoke({"history": history, "input": texto})

            # Guardar en memoria
            self.memory6.save_context({"input": texto}, {"output": respuesta.content})

            # Mostrar TODA la conversación
            historial_completo = ""
            for msg in self.memory6.buffer:
                role = msg.type.upper()
                historial_completo += f"{role}: {msg.content}\n\n"

            self.textEdit_8.setPlainText(historial_completo.strip())

        except Exception as e:
            self.textEdit_8.setPlainText(f"❌ Error:\n{e}")

    # ============================================
    # ===== Modelo 7:. memoria con json ==========
    # ============================================

    def configurar_modelo7(self):
        load_dotenv()
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

        # Modelo LLM
        self.llm7 = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7
        )

        # Archivo donde se guarda la memoria
        self.MEMORY_FILE_7 = "memoria.json"

        # Crear memoria interna
        self.memory7 = ConversationBufferMemory(return_messages=True)

        # Cargar la memoria previa desde archivo
        self.cargar_memoria7()

        # Prompt con historial
        self.prompt7 = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente que recuerda toda la conversación previa del usuario."),
            ("placeholder", "{history}"),
            ("human", "{input}")
        ])


    def guardar_memoria7(self):
        """Guarda el historial de la conversación en memoria.json"""
        data = self.memory7.load_memory_variables({})

        history_text = []
        for msg in data.get("history", []):
            if hasattr(msg, "type") and hasattr(msg, "content"):
                history_text.append({
                    "type": msg.type,
                    "content": msg.content
                })

        with open(self.MEMORY_FILE_7, "w", encoding="utf-8") as f:
            json.dump({"history": history_text}, f, ensure_ascii=False, indent=2)


    def cargar_memoria7(self):
        """Carga el historial desde memoria.json y lo agrega a ConversationBufferMemory"""
        if os.path.exists(self.MEMORY_FILE_7):
            with open(self.MEMORY_FILE_7, "r", encoding="utf-8") as f:
                data = json.load(f)

                for msg in data.get("history", []):
                    if msg["type"] == "human":
                        self.memory7.chat_memory.add_user_message(msg["content"])
                    elif msg["type"] == "ai":
                        self.memory7.chat_memory.add_ai_message(msg["content"])


    def responder_langchain7(self):
        try:
            texto = self.lineEdit_16.text().strip()

            if texto == "":
                self.textEdit_14.setPlainText("⚠ Escribe un mensaje primero.")
                return

            self.textEdit_14.setPlainText("🤖 Procesando modelo 7...\n")
            QtWidgets.QApplication.processEvents()

            # Cargar historial existente
            history = self.memory7.load_memory_variables({}).get("history", [])

            # Cadena con prompt + modelo
            chain = self.prompt7 | self.llm7

            # Obtener respuesta del modelo
            respuesta = chain.invoke({
                "history": history,
                "input": texto
            })

            # Guardar en memoria la nueva interacción
            self.memory7.save_context(
                {"input": texto},
                {"output": respuesta.content}
            )

            # Guardar en archivo memoria.json
            self.guardar_memoria7()

            # ----- Mostrar toda la conversación en textEdit_14 -----
            salida = ""
            for msg in self.memory7.chat_memory.messages:
                tipo = "Usuario" if msg.type == "human" else "Asistente"
                salida += f"{tipo}: {msg.content}\n\n"

            self.textEdit_14.setPlainText(salida.strip())

        except Exception as e:
            self.textEdit_14.setPlainText(f"❌ Error:\n{e}")

    # modelo8_openai.py



 # ================================
# === MODELO 8: RAG con Gemini sin langchain-community ===
# ================================

    # ================================================================
    # MODELO 8 → Gemini 1.5 Flash + PDF (sin langchain-community)
    # ================================================================

    def configurar_modelo8(self):
        from langchain_google_genai import ChatGoogleGenerativeAI
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        from PyQt5.QtWidgets import QFileDialog
        from pypdf import PdfReader

        # Modelo Gemini
        self.llm8 = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3,
            max_output_tokens=2048
        )

        self.chunks_pdf8 = []        # Aquí guardamos los pedazos del PDF
        self.pdf_ruta_8 = None

        # CONEXIÓN DE BOTONES (aquí ya puede ver las funciones porque están más abajo)
        self.pushButton_cargarPDF.clicked.connect(self.cargar_pdf_modelo8)
        self.pushButton_langchain8.clicked.connect(self.responder_sin_vectorstore)

    # ----------------------------------------------------------------
    # Función para cargar el PDF
    # ----------------------------------------------------------------
    def cargar_pdf_modelo8(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar PDF", "", "Archivos PDF (*.pdf)"
        )
        if not ruta:
            self.label_pdfCargado.setText("No seleccionaste ningún PDF")
            return

        self.pdf_ruta_8 = ruta
        self.label_pdfCargado.setText(f"PDF cargado:\n{ruta.split('/')[-1]}")
        self.procesar_pdf_simple()

    # ----------------------------------------------------------------
    # Función para dividir el PDF en chunks
    # ----------------------------------------------------------------
    def procesar_pdf_simple(self):
        try:
            from pypdf import PdfReader
            reader = PdfReader(self.pdf_ruta_8)
            texto = ""
            for page in reader.pages:
                texto_extraido = page.extract_text()
                if texto_extraido:
                    texto += texto_extraido + "\n"

            from langchain.text_splitter import RecursiveCharacterTextSplitter
            splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=200)
            self.chunks_pdf8 = splitter.split_text(texto)

            self.textEdit_15.setPlainText(
                f"¡Listo! PDF cargado con {len(self.chunks_pdf8)} fragmentos.\n"
                "Puedes hacer preguntas sobre el documento."
            )
        except Exception as e:
            self.textEdit_15.setPlainText(f"Error al procesar el PDF:\n{e}")

    # ----------------------------------------------------------------
    # Función para responder usando solo Gemini + contexto del PDF
    # ----------------------------------------------------------------
    def responder_sin_vectorstore(self):
        pregunta = self.lineEdit_17.text().strip()
        if not pregunta:
            self.textEdit_15.setPlainText("Escribe una pregunta por favor")
            return
        if not self.chunks_pdf8:
            self.textEdit_15.setPlainText("Primero carga un PDF")
            return

        self.textEdit_15.setPlainText("Gemini está leyendo el PDF...")
        
        # Tomamos máximo 10-12 chunks (cabe perfecto en el contexto de gemini-1.5-flash)
        contexto = "\n\n".join(self.chunks_pdf8[:12])

        prompt = f"""
Eres un asistente amable, experto que responde solo con la información del siguiente texto extraído de un PDF.

Si no encuentras la respuesta claramente en el texto, responde exactamente:
"No encontré esa información en el documento."

Texto del PDF:
{contexto}

Pregunta del usuario: {pregunta}

Respuesta en español, clara y concisa:"""

        try:
            respuesta = self.llm8.invoke(prompt)
            texto_respuesta = respuesta.content.strip()
            self.textEdit_15.setPlainText(texto_respuesta)
        except Exception as e:
            self.textEdit_15.setPlainText(f"Error con Gemini:\n{e}")
        # ============================================
        # ============= MOVER VENTANA ================
        # ============================================
    def mousePressEvent(self, event):
            self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
            if not self.isMaximized() and event.buttons() == QtCore.Qt.LeftButton:
                try:
                    self.move(self.pos() + event.globalPos() - self.clickPosition)
                    self.clickPosition = event.globalPos()
                    event.accept()
                except AttributeError:
                    pass


    # ============================================
    # =============== MENÚ LATERAL ===============
    # ============================================
    def mover_menu(self):
        width = self.frame_lateral.width()
        normal = 0

        if width == 0:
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
