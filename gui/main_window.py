from PyQt5.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget, QTextEdit
from molecules.basic_molecules import water, methane, ammonia
from simulation.quantum import QuantumCalculator
from visualization.plotter_3d import Molecule3DViewer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ChemSim")
        self.viewer = Molecule3DViewer()
        self.calc = QuantumCalculator()

        w = QWidget()
        layout = QVBoxLayout()

        btn = QPushButton("Load Water")
        btn.clicked.connect(self.load_water)
        layout.addWidget(btn)

        self.out = QTextEdit()
        layout.addWidget(self.out)

        w.setLayout(layout)
        self.setCentralWidget(w)

    def load_water(self):
        mol = water()
        self.viewer.display(mol)
        res = self.calc.calculate_energy(mol)
        self.out.setText(str(res))
