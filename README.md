  # THz-AoA-Simulation
This project implements a graphical user interface (GUI) and algorithmic framework for simulating angle-of-arrival (AoA) and angle-of-departure (AoD) estimation in Terahertz (THz) communication systems. It utilizes a two-step beamforming scan approach for precise directional detection of wireless signals using antenna arrays.
1. Algorithm Module: aoa_estimation.py:
 Implements signal modeling and detection based on array steering vectors.
 Supports molecular absorption attenuation modeling relevant at THz frequencies.
 Implements the two-step AoA/AoD estimation algorithm:

  Step 1: Coarse Sector Scanning at a low frequency to identify promising sectors.
  
  Step 2: Fine Beam Scanning within confirmed coarse sectors at a higher frequency for precise direction estimation.

 Simulation accounts for antenna element spacing, number of elements, frequency bands, and room environment.
 Outputs detected angle pairs as tuples of (AoD, AoA) in degrees for visualization or further analysis.

2. Antenna Array Model: array_model.py:
   
 Provides utilities for generating antenna element positions in 3D Uniform Planar Array (UPA) configurations.
 Computes steering vectors for arbitrary elevation and azimuth angles to simulate array responses to directional signals.
 Supports realistic 3D geometric modeling of antenna arrays necessary for beamforming and direction estimation.

3. GUI Modules: 
  thz_aoa_gui.py (PyQt5-based):

  Rich GUI interface with input fields for parameters like antenna elements, spacing, room size, absorption coefficients, frequencies, and scanning parameters.
  Visualization of detected beams using matplotlib embedded in the GUI.
  Includes antenna array geometry visualization using pyroomacoustics, enhancing user insight into the spatial setup.
   main_gui.py (Tkinter-based):
  A simpler GUI alternative using Tkinter for quick parameter input and simulation execution.
  Embeds matplotlib plots for displaying AoD/AoA estimation results directly within the window.

4. Visualization: visualization.py:
   
  Contains plotting functions for:
  Scatter plotting detected AoD/AoA beam pairs.
  Plotting the geometry of antenna arrays with element positions.
  Utilizes matplotlib for interactive and clear visual representations.

5. Simulation Environment Integration:
   
Uses pyroomacoustics to model the physical environment including room dimensions and microphone/antenna array placements.
Simulates signal propagation and reception considering spatial parameters relevant to THz communication setups.


 
