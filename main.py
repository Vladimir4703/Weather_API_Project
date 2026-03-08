import sys

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6 import uic

import ws


class Window(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('weather_ui.ui', self)

        self.search.clicked.connect(self.onSearch)

    def onSearch(self):
        weather = ws.get_weather(self.query.text().strip())

        if weather:
            icon = QPixmap()
            icon.loadFromData(weather['icon'])
            self.icon.setPixmap(icon)

            self.temperature.setText(f'<html>Temperature: {weather['temperature']} &deg;C</html>')
            self.wind_speed.setText(f'Wind speed: {weather['wind_speed']} km/h')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())