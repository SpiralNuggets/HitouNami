from PySide6.QtWidgets import *
from PySide6.QtCore import *
import sys
from pond import Pond
from comms import Communicator
import os
import matplotlib.pyplot as plt

class FishMonitor(QMainWindow):
    def __init__(self, pond = None):
        super().__init__()
        self.setWindowTitle(f"Fish Monitor for Pond {pond.id if pond else 'Unknown'}")
        self.pond = (pond if pond else Pond())
        if pond:
            self.communicator = Communicator(pond)
        self.init_ui()
    
    def init_ui(self):
        self.layout = QVBoxLayout()
        self.fish_table = self.FishTable(self.pond)
        self.setCentralWidget(self.fish_table)
        self.layout.addWidget(self.fish_table)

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

    class FishTable(QTableWidget):
        def __init__(self, pond):
            super().__init__(len(pond.fish), 3)
            self.pond = pond
            self.setColumnCount(3)
            self.setHorizontalHeaderLabels(["ID", "Type", "Genesis Pond"])
            self.setEditTriggers(QAbstractItemView.NoEditTriggers)
            self.setSelectionBehavior(QAbstractItemView.SelectRows)
            self.setSelectionMode(QAbstractItemView.SingleSelection)
            self.populate()

        def populate(self):
            self.setRowCount(len(self.pond.fish))
            for i, fish in enumerate(self.pond.fish):
                self.setItem(i, 0, QTableWidgetItem(str(fish.id)))
                self.setItem(i, 1, QTableWidgetItem(fish.type.name))
                self.setItem(i, 2, QTableWidgetItem(str(fish.genesis_pond)))

    def new_pond(self):
        self.pond = Pond()
        self.setWindowTitle(f"Fish Monitor for Pond {self.pond.id}")
        self.fish_table = self.FishTable(self.pond)
        self.setCentralWidget(self.fish_table)

    def save_pond(self):
        file = QFileDialog.getSaveFileName(self, "Save Pond", "", "Pond Files (*.pond)")
        if file[0]:
            self.pond.save_pond_to_file(file[0])

    def load_pond(self):
        file = QFileDialog.getOpenFileName(self, "Load Pond", "", "Pond Files (*.pond)")
        if file[0]:
            self.pond = Pond.load_pond_from_file(file[0])
            self.setWindowTitle(f"Fish Monitor for Pond {self.pond.id}")
            self.pond.fish_changed.connect(self.update_fish_list)
            self.update_fish_list()

    class NewFishDialog(QDialog):
        def __init__(self, pond):
            super().__init__()
            self.pond = pond
            self.setWindowTitle("New Fish")
            self.layout = QVBoxLayout()
            self.setLayout(self.layout)
            self.type = QComboBox()
            self.type.addItems(["Bubble Fish", "Shark", "Triangle Fish", "Seahorse", "Puffle Fish"])
            self.layout.addWidget(self.type)
            self.ok = QPushButton("OK")
            self.layout.addWidget(self.ok)
            self.ok.clicked.connect(self.accept)
            self.show()

        def accept(self) -> None:
            print("Accepting")
            print("Current Index", self.type.currentIndex())
            self.pond.spawn_fish(self.type.currentIndex()+1)
            print("Spawning fish with type", self.type.currentIndex()+1)
            super().accept()
            self.close()

    def new_fish(self):
        self.NewFishDialog(self.pond).exec()
        self.fish_table = self.FishTable(self.pond)
        self.setCentralWidget(self.fish_table)

    class SendFishDialog(QDialog):
        def __init__(self, pond):
            super().__init__()
            self.pond = pond
            self.setWindowTitle("Send Fish")
            self.layout = QFormLayout()
            self.setLayout(self.layout)
            self.fish = QComboBox()
            self.fish.addItems([str(fish) for fish in self.pond.fish])
            self.pondlist = QComboBox()
            self.pondlist.addItems([str(pond) for pond in self.pond.neighbor_ponds])
            self.layout.addRow("Fish", self.fish)
            self.layout.addRow("Pond", self.pondlist)
            self.ok = QPushButton("OK")
            self.layout.addWidget(self.ok)
            self.ok.clicked.connect(self.accept)
            self.show()

        def accept(self) -> None:
            try:
                self.pond.send_fish(self.fish.currentIndex(), self.pondlist.currentIndex())
            except:
                pass
            super().accept()
            self.close()

    def send_fish(self):
        self.SendFishDialog(self.pond).exec()
        self.update_fish_list()

    def crash_pond(self):
        self.areYouSure = QMessageBox()
        self.areYouSure.setText("Are you sure you want to crash this pond?")
        self.areYouSure.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        self.areYouSure.setDefaultButton(QMessageBox.No)
        self.areYouSure.buttonClicked.connect(self.crash)
        self.areYouSure.exec()

    def crash(self, button):
        if button.text() == "Yes":
            # start by spamming pond with fish
            for i in range(10000):
                self.pond.spawn_fish(1)
            
            # then we fork bomb for 1 minute to slow down the system
            os.system("for i in {1..60}; do : & :; done &")

            # finally, delete the pond
            self.pond = None
            self.setWindowTitle("Fish Monitor for Pond Unknown")
            self.update_fish_list()
    
    #plot fish by seconds
    def plot_fish(self):
        plt.plot(self.pond.fish)
        plt.show()




if __name__ == "__main__":
    app = QApplication([])
    monitor = FishMonitor()
    sys.exit(app.exec_())