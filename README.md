 # Terahertz (THz) Two-Step AoA Estimation Simulator

This project provides a simulation framework and graphical user interfaces to study Angle of Arrival (AoA) and Angle of Departure (AoD) estimation techniques for Terahertz (THz) wireless communication systems. It features a two-step beam scanning algorithm designed for high-frequency directional signal detection.

## Key Features

### 1. Algorithm Module: `aoa_estimation.py`

- Simulates signal modeling and detection using array steering vectors.
- Models molecular absorption attenuation relevant for THz frequencies.
- Implements a **two-step AoA/AoD estimation**:
  - **Step 1:** Coarse sector scanning at a lower frequency to identify promising sectors.
  - **Step 2:** Fine beam scanning at a higher frequency within detected sectors for accurate direction estimation.
- Accounts for antenna parameters, frequency bands, molecular absorption, and room environment effects.
- Outputs detected angle pairs (AoD, AoA) in degrees.

### 2. Antenna Array Model: `array_model.py`

- Generates 3D Uniform Planar Array (UPA) element coordinates on the x-y plane.
- Computes steering vectors for three-dimensional angles (elevation and azimuth).
- Supports realistic antenna array geometry modeling for beamforming.

### 3. GUI Modules

- **PyQt5 GUI (`thz_aoa_gui.py`):**
  - Provides a rich input form for simulation parameters like antenna elements, spacing, room size, molecular absorption, frequencies, and scanning parameters.
  - Integrates matplotlib plots for detected beam visualization.
  - Visualizes antenna array geometry using `pyroomacoustics`.
  
- **Tkinter GUI (`main_gui.py`):**
  - Offers a simpler, lightweight interface for quick simulation runs.
  - Embeds matplotlib plots for AoD/AoA estimation results.

### 4. Visualization: `visualization.py`

- Contains plotting utilities for:
  - Detected AoD/AoA beam pairs scatter plots.
  - Display of antenna array element positions.
- Uses matplotlib for clear, interactive visual outputs.

### 5. Simulation Environment Integration

- Utilizes `pyroomacoustics` for modeling room dimensions and antenna/microphone array placements.
- Simulates signal propagation and detection considering spatial and environmental parameters relevant for THz wireless systems.

## Installation and Setup

- Requires Python 3.x with packages: `numpy`, `matplotlib`, `pyroomacoustics`, `PyQt5` (for PyQt GUI), and optionally `tkinter` (usually included with Python).
- Install dependencies via pip:

pip install numpy matplotlib pyroomacoustics PyQt5
## Usage
### Run PyQt5 GUI


python thz_aoa_gui.py
### Run Tkinter GUI

python main_gui.py

## License

This project is open source and free to use under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

Anushka Sarkar  
Email: anushkasarkar0807@gmail.com  
GitHub: [github.com/anushkasarkar0807](https://github.com/anushkasarkar0807)




 
