import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QVBoxLayout, QWidget
from PyQt5.QtWebEngineWidgets import QWebEngineView

class SimpleBrowser (QMainWindow):
        def __init__(self):
                super().__init__()
                self.setWindowTitle('Luna')
                self.setGeometry(100, 100, 1024, 768)

                self.browser = QWebEngineView()
                self.browser.setUrl(QUrl('https://sites.google.com/view/luna-search/home'))

                self.url_bar = QLineEdit()
                self.url_bar.returnPressed.connect(self.navigate_to_url)

                layout = QVBoxLayout()
                layout.addWidget(self.url_bar)
                layout.addWidget(self.browser)

                container = QWidget()
                container.setLayout(layout)
                self.setCentralWidget(container)

        def navigate_to_url(self):
                url = self.url_bar.text()
                if not url.startswith('http'):
                    url = 'http://' + url
                self.browser.setUrl(QUrl(url))

app = QApplication(sys.argv)
window = SimpleBrowser()
window.show()
sys.exit(app.exec_()) 
