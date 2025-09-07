import sys
import numpy as np
import pyroomacoustics as pra
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QFormLayout, QMessageBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

from aoa_estimation import two_step_aoa_algorithm  # Your existing algorithm module
from visualization import plot_detected_beams       # Your existing plot function module

class THzAoAGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Terahertz Two-Step AoA Estimation Simulator")

        # Create form layout for inputs
        form_layout = QFormLayout()

        self.input_elements = QLineEdit("16")
        form_layout.addRow("Number of Antenna Elements (M):", self.input_elements)

        self.input_spacing = QLineEdit("0.5e-3")
        form_layout.addRow("Antenna Element Spacing (m):", self.input_spacing)

        self.input_room_size = QLineEdit("10,10")
        form_layout.addRow("Room Size (L,W) in meters:", self.input_room_size)

        self.input_molecular_abs = QLineEdit("0.1")
        form_layout.addRow("Molecular Absorption Coefficient:", self.input_molecular_abs)

        self.input_true_aoa = QLineEdit("65")
        form_layout.addRow("True AoA (degrees):", self.input_true_aoa)

        self.input_true_aod = QLineEdit("45")
        form_layout.addRow("True AoD (degrees):", self.input_true_aod)

        self.input_freq_low = QLineEdit("60")
        form_layout.addRow("Low Frequency (GHz):", self.input_freq_low)

        self.input_freq_high = QLineEdit("300")
        form_layout.addRow("High Frequency (GHz):", self.input_freq_high)

        self.input_num_sectors = QLineEdit("6")
        form_layout.addRow("Number of Sectors (Coarse Estimation):", self.input_num_sectors)

        self.input_beams_per_sector = QLineEdit("6")
        form_layout.addRow("Beams Per Sector (Fine Estimation):", self.input_beams_per_sector)

        self.run_button = QPushButton("Run Simulation")
        self.run_button.clicked.connect(self.run_simulation)

        self.figure, self.ax = plt.subplots(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)

        main_layout = QVBoxLayout()
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.run_button)
        main_layout.addWidget(self.canvas)

        self.setLayout(main_layout)

    def run_simulation(self):
        try:
            M = int(self.input_elements.text())
            d = float(self.input_spacing.text())
            room_size_text = self.input_room_size.text()
            room_dims = tuple(float(x.strip()) for x in room_size_text.split(','))
            molecular_abs = float(self.input_molecular_abs.text())
            true_aoa = float(self.input_true_aoa.text())
            true_aod = float(self.input_true_aod.text())
            freq_low = float(self.input_freq_low.text()) * 1e9
            freq_high = float(self.input_freq_high.text()) * 1e9
            num_sectors = int(self.input_num_sectors.text())
            beams_per_sector = int(self.input_beams_per_sector.text())
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Please enter valid numeric values in all fields.")
            return

        detected_pairs = two_step_aoa_algorithm(
            true_dir_deg=true_aoa,
            M=M,
            d=d,
            num_sectors=num_sectors,
            beams_per_sector=beams_per_sector,
            freq_low=freq_low,
            freq_high=freq_high,
            true_aod_deg=true_aod,
            molecular_abs=molecular_abs,
            room_size=room_dims
        )

        self.ax.clear()
        if detected_pairs:
            plot_detected_beams(detected_pairs, ax=self.ax)
        else:
            self.ax.text(0.5, 0.5, "No beams detected", ha='center', va='center')
            self.ax.set_axis_off()
        self.canvas.draw()

        self.visualize_array_geometry(M, d, room_dims)

    def visualize_array_geometry(self, M, d, room_dims):
        length, width = room_dims
        room = pra.ShoeBox([length, width])
        center = np.array([length / 2, width / 2])
        phi = 0  # no rotation

        mic_array = pra.linear_2D_array(center, M, phi, d)
        room.add_microphone_array(mic_array)
        room.plot()
        plt.title("Antenna Array Geometry")
        plt.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    gui = THzAoAGUI()
    gui.show()
    sys.exit(app.exec_())
