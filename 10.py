import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel

# Создаем приложение
app = QApplication(sys.argv)

# Создаем главное окно
window = QWidget()
window.setWindowTitle("Мой первый PyQt GUI")
window.resize(300, 200)  # Ширина, высота

# Создаем вертикальный layout
layout = QVBoxLayout()

# Добавляем метку
label = QLabel("Привет, PyQt5 работает!")
layout.addWidget(label)

# Добавляем кнопку
button = QPushButton("Нажми меня")

def on_button_click():
    label.setText("Кнопка была нажата!")

button.clicked.connect(on_button_click)
layout.addWidget(button)

# Устанавливаем layout для о
window.setLayout(layout)

# Показываем окно
window.show()

# Запускаем приложение
sys.exit(app.exec_())