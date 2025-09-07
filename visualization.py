
import matplotlib.pyplot as plt

def plot_detected_beams(detected_pairs, ax=None, title="Detected AoD/AoA Beam Pairs"):
    """
    Scatter plot of detected (AoD, AoA) beam pairs.
    Args:
    - detected_pairs: list of tuples (AoD, AoA) in degrees
    - ax: matplotlib axis (optional)
    - title: plot title
    """
    if not detected_pairs:
        print("No detected beams to display.")
        return

    aoD, aoA = zip(*detected_pairs)

    if ax is None:
        plt.figure(figsize=(6,6))
        plt.scatter(aoD, aoA, c='red', marker='x')
        plt.xlabel("Angle of Departure (degrees)")
        plt.ylabel("Angle of Arrival (degrees)")
        plt.title(title)
        plt.grid(True)
        plt.axis([0, 180, 0, 180])
        plt.tight_layout()
        plt.show()
    else:
        ax.scatter(aoD, aoA, c='red', marker='x')
        ax.set_xlabel("Angle of Departure (degrees)")
        ax.set_ylabel("Angle of Arrival (degrees)")
        ax.set_title(title)
        ax.grid(True)
        ax.axis([0, 180, 0, 180])

def plot_array_geometry(array_positions, title="Antenna Array Geometry"):
    """
    Plot 2D antenna element positions.
    Args:
    - array_positions: Nx2 array of element (x,y) positions
    """
    plt.figure(figsize=(6,3))
    plt.scatter(array_positions[:, 0], array_positions[:,1], c='blue')
    plt.xlabel("X position (m)")
    plt.ylabel("Y position (m)")
    plt.title(title)
    plt.grid(True)
    plt.axis('equal')
    plt.tight_layout()
    plt.show()
