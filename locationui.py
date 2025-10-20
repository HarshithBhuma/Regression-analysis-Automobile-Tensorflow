import sys
import os
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QPushButton, QAction, QLineEdit, QMessageBox,QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import pyqtSlot
import location as loc
import cpptfr1 as c

class App(QMainWindow):
	 
	def __init__(self):
		super().__init__()
		self.title = 'Location'
		self.left = 500
		self.top = 200
		self.width = 400
		self.height = 200
		self.initUI()
	 
	def initUI(self):
		city, state = loc.main()
		if city=='Erragadda':
			city = 'Hyderabad'
		self.setWindowTitle(self.title)
		self.setGeometry(self.left, self.top, self.width, self.height)

		# Create textbox
		self.textbox = QLabel(city, self)
		self.textbox.move(160, 20)
		self.textbox.resize(280,40)

		# Create textbox
		self.textbox2 = QLabel(state, self)
		self.textbox2.move(160, 50)
		self.textbox2.resize(280, 40)

		# Create a button in the window
		self.button = QPushButton('Back', self)
		self.button.move(140,100)
		self.button.clicked.connect(self.back)
		 
		# connect button to function on_click
		self.show()
	 
	@pyqtSlot()
	def back(self):
		os.system("python cpptfr1.py")
		self.close()
	 
if __name__ == '__main__':
	app = QApplication(sys.argv)
	ex = App()
	sys.exit(app.exec_())