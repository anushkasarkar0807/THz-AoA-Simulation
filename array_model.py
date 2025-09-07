import numpy as np

def array_positions_3d(Mx, My, d):
    """
    Generate 3D positions of Uniform Planar Array (UPA) elements on the x-y plane.
    
    Args:
    - Mx: number of antenna elements along x-axis
    - My: number of antenna elements along y-axis
    - d: element spacing (meters)
    
    Returns:
    - numpy array of shape (Mx*My, 3) with (x, y, z) coordinates (z=0 in this example)
    """
    positions = []
    for ix in range(Mx):
        for iy in range(My):
            positions.append([ix * d, iy * d, 0])  # elements lie on the z=0 plane
    return np.array(positions)

def steering_vector_3d(theta_rad, phi_rad, Mx, My, d, wavelength):
    """
    Calculate the steering vector for a 3D angle (elevation theta and azimuth phi).
    
    Args:
    - theta_rad: elevation angle in radians (0 = vertical up, π/2 = horizontal plane)
    - phi_rad: azimuth angle in radians (0 = x-axis, increasing towards y-axis)
    - Mx: number of antenna elements along x-axis
    - My: number of antenna elements along y-axis
    - d: element spacing (meters)
    - wavelength: wavelength of the signal (meters)
    
    Returns:
    - complex numpy array of shape (Mx*My,), representing phase shifts of the steering vector
    """
    k = 2 * np.pi / wavelength  # wave number
    
    # Direction unit vector in 3D from spherical coordinates
    direction = np.array([
        np.sin(theta_rad) * np.cos(phi_rad), 
        np.sin(theta_rad) * np.sin(phi_rad), 
        np.cos(theta_rad)
    ])
    
    positions = array_positions_3d(Mx, My, d)  # shape: (Mx*My, 3)
    
    # Calculate phase shifts by projecting positions onto wave direction
    phase_shifts = k * np.dot(positions, direction)
    
    return np.exp(1j * phase_shifts)

# Example usage
if __name__ == "__main__":
    Mx, My = 8, 8           # 8x8 planar array elements
    d = 0.5                 # element spacing 0.5 meters
    wavelength = 0.3        # wavelength 0.3 meters (e.g. ~1 GHz frequency)
    
    theta_deg = 45          # elevation angle in degrees
    phi_deg = 30            # azimuth angle in degrees
    
    theta_rad = np.deg2rad(theta_deg)
    phi_rad = np.deg2rad(phi_deg)
    
    sv = steering_vector_3d(theta_rad, phi_rad, Mx, My, d, wavelength)
    
    print("Array element positions (first 5):")
    print(array_positions_3d(Mx, My, d)[:5])
    
    print(f"Steering vector for theta={theta_deg}°, phi={phi_deg}°:")
    print(sv)
    print("Steering vector shape:", sv.shape)


