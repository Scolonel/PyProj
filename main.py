# подключаем необходимые пакеты
from PyQt5.QtWidgets import QApplication
from PyQt5 import uic

def hello_world():
        form.label.setText('Привет, мир!')

Form, Window = uic.loadUiType("designer.ui")
app =QApplication([])
window, form = Window(), Form()
form.setupUi(window)
window.show()

form.pushButton.clicked.connect(hello_world)
app.exec_()


