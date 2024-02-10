from PySide6.QtWidgets import *
from PySide6.QtCore import *

from pond import Pond

class FishMonitor(QMainWindow):
    def __init__(self, pond = None):
        super().__init__()
        self.setWindowTitle(f"Fish Monitor for Pond {pond.id if pond else 'Unknown'}")
        self.pond = pond
        self.pond.fish_changed.connect(self.update_fish_list)
        self.init_ui()
    
    def init_ui(self):
        self.layout = QVBoxLayout()
        self.fish_table = QTableWidget()
        self.fish_table.setColumnCount(3)
        self.fish_table.setHorizontalHeaderLabels(["ID", "Type", "Genesis Pond"])
        self.layout.addWidget(self.fish_table)
        self.setCentralWidget(self.fish_table)

        self.filemenu = self.menuBar().addMenu("&File")
        self.filemenu.addAction("New Pond", self.new_pond)
        self.filemenu.addAction("Save...", self.save_pond)
        self.filemenu.addAction("Load...", self.load_pond)


        self.toolbar = QToolBar()
        self.toolbar.addAction("New Pond", self.new_pond)
        self.toolbar.addAction("New Fish", self.new_fish)
        self.toolbar.addAction("Send Fish", self.send_fish)
        self.toolbar.addAction("Crash Pond", self.crash_pond)
        self.toolbar.addAction("Save Pond", self.save_pond)

        self.addToolBar(self.toolbar)
        

        self.setLayout(self.layout)
        self.show()

        self.update_fish_list()
    
    def update_fish_list(self):
        self.fish_table.setRowCount(len(self.pond.fish))
        for i, fish in enumerate(self.pond.fish):
            self.fish_table.setItem(i, 0, QTableWidgetItem(str(fish.id)))
            self.fish_table.setItem(i, 1, QTableWidgetItem(fish.type.name))
            self.fish_table.setItem(i, 2, QTableWidgetItem(str(fish.genesis_pond)))
        
        