# main_gui.py
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pyroomacoustics as pra
from aoa_estimation import two_step_aoa_algorithm

def run_simulation():
    # Read user inputs from GUI, e.g. freq, sectors
    true_dir = float(angle_entry.get())
    M = int(elements_entry.get())
    d = 0.5e-3  # example spacing
    
    # Setup room and array in pyroomacoustics
    room_dim = [10, 10]
    room = pra.ShoeBox(room_dim)
    mic_array = pra.circular_2D_array(center=[5,5], n_mics=M, radius=0.1)
    room.add_microphone_array(mic_array)
    
    # Run two-step AoA algorithm
    results = two_step_aoa_algorithm(true_dir, M, d)
    
    # Plot results inside GUI
    fig, ax = plt.subplots()
    ax.plot([r[0] for r in results], [r[1] for r in results], 'o-')
    ax.set_xlabel("AoD (deg)")
    ax.set_ylabel("AoA (deg)")
    ax.set_title("Two-Step AoA Estimation Results")
    
    canvas = FigureCanvasTkAgg(fig, master=root)  # root is your Tkinter window
    canvas.draw()
    canvas.get_tk_widget().pack()

# Setup Tkinter window with entry boxes, run button, plot area, etc.
root = tk.Tk()
angle_entry = tk.Entry(root)
elements_entry = tk.Entry(root)
run_button = tk.Button(root, text="Run Simulation", command=run_simulation)
angle_entry.pack()
elements_entry.pack()
run_button.pack()
root.mainloop()
