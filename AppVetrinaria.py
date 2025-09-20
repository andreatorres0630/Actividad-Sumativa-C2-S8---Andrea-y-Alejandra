# APLICACIÓN VETERINARIA

from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QMessageBox, QTableWidget, QTableWidgetItem, QSpinBox)
from PyQt5.QtGui import QIcon
import sys

# Función principal
app = QApplication(sys.argv)

# Ventana principal
ventana = QWidget()
ventana.setWindowTitle("Gestión Veterinaria 🐾") # Título de la ventana
ventana.setStyleSheet("background-color: #F2F2F2;") # Fondo gris claro
ventana.setGeometry(1150, 600, 920, 600) # Posición y tamaño (x, y, ancho, alto)

icono = QIcon("veterinary.ico") # Se carga un icono para la ventana
ventana.setWindowIcon(icono)

# Layout principal
layout = QVBoxLayout()

# ---- Widgets de entrada ----

# Nombre de la mascota
lblMascota = QLabel("Nombre de la mascota:") # Etiqueta
lblMascota.setStyleSheet("font-family: Verdana") # Fuente
entradaMascota = QLineEdit()  # Campo de texto
entradaMascota.setStyleSheet("font-family: Verdana")

# Especie de la mascota
lblEspecie = QLabel("Especie:") # Etiqueta
lblEspecie.setStyleSheet("font-family: Verdana") # Fuente
entradaEspecie = QLineEdit()  # Campo de texto
entradaEspecie.setStyleSheet("font-family: Verdana")

# Edad de la mascota
lblEdad = QLabel("Edad (años):") # Etiqueta
lblEdad.setStyleSheet("font-family: Verdana") # Fuente
entradaEdad = QSpinBox() # Selector numérico
entradaEdad.setRange(0, 50)  # rango de edad en años
entradaEdad.setStyleSheet("font-family: Verdana")

# Nombre del dueño
lblDueno = QLabel("Nombre del dueño:") # Etiqueta
lblDueno.setStyleSheet("font-family: Verdana") # Fuente
entradaDueno = QLineEdit() # Campo de texto
entradaDueno.setStyleSheet("font-family: Verdana")

# Teléfono del dueño
lblContacto = QLabel("Teléfono del dueño:") # Etiqueta
lblContacto.setStyleSheet("font-family: Verdana") # Fuente
entradaContacto = QLineEdit() # Campo de texto
entradaContacto.setStyleSheet("font-family: Verdana")

# Botón registro
def registrar():
    # Obtener datos de los campos
    nombre = entradaMascota.text()
    especie = entradaEspecie.text()
    edad = str(entradaEdad.value())
    dueno = entradaDueno.text()
    contacto = entradaContacto.text()

    # Validación de campos vacíos
    if nombre == "" or especie == "" or dueno == "" or contacto == "":
        QMessageBox.warning(ventana, "Error", "Debe llenar todos los campos.")
        return  # Sale de la función si hay campos vacíos
    
    # Insertar fila en la tabla
    fila = tabla.rowCount() # Obtiene el número de filas actuales
    tabla.insertRow(fila) # Inserta una fila nueva

    # Asignar valores a las celdas de la fila
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(especie))
    tabla.setItem(fila, 2, QTableWidgetItem(edad))
    tabla.setItem(fila, 2, QTableWidgetItem(dueno))
    tabla.setItem(fila, 3, QTableWidgetItem(contacto))

    QMessageBox.information(ventana, "¡Se registró con éxito!", f"Mascota '{nombre}' registrada.") # Mensaje de éxito

    # Se limpian los campos después de registrar
    entradaMascota.clear()
    entradaEspecie.clear()
    entradaEdad.setValue(0)
    entradaDueno.clear()
    entradaContacto.clear()

# Crear botón y conectar con la función registrar
botonRegistrar = QPushButton("Registrar Mascota")
botonRegistrar.clicked.connect(registrar)

botonRegistrar.setStyleSheet("""
    background-color: #BB8A81;
    color: black;
    font-family: Verdana;
""")

# Tabla para mostrar registros
tabla = QTableWidget()
tabla.setColumnCount(4) # Definir número de columnas
tabla.setHorizontalHeaderLabels(["Mascota", "Especie", "Edad", "Dueño", "Contacto"])
tabla.setStyleSheet("font-family: Verdana, background-color: #F0D7D3")

# Se agregan los widgets al layout
widgets = [lblMascota, entradaMascota,
           lblEspecie, entradaEspecie,
           lblEdad, entradaEdad,
           lblDueno, entradaDueno,
           lblContacto, entradaContacto,
           botonRegistrar, tabla]

for w in widgets:
    layout.addWidget(w) # Se agrega cada widget al layout vertical

ventana.setLayout(layout)
ventana.show()
sys.exit(app.exec_()) # Ejecuta la aplicación hasta que el usuario la cierre
