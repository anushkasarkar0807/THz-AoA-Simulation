import numpy as np

def array_positions(M, d):
    """
    Generate 1D Uniform Linear Array (ULA) positions along x-axis.
    """
    return np.array([[i * d, 0, 0] for i in range(M)])

def steering_vector_3d(theta_rad, M, d, wavelength):
    """
    Calculate the steering vector for a 3D angle assuming a ULA on x-axis.
    Only azimuth angle considered here by projecting cos(theta) onto x-axis.
    """
    k = 2 * np.pi / wavelength
    pos = array_positions(M, d)[:, 0]  # x positions
    phase_shifts = k * pos * np.cos(theta_rad)
    return np.exp(1j * phase_shifts)

def apply_molecular_absorption(power, molecular_abs_coeff, distance):
    """
    Apply molecular absorption loss over distance as exponential decay.
    """
    return power * np.exp(-molecular_abs_coeff * distance)

def transmit_and_listen(tx_angles_deg, rx_angles_deg, freq_hz, true_dir_deg, M, d, molecular_abs, distance, threshold=0.7):
    """
    Simulate signal detection over Tx and Rx angular grids.
    Returns list of (tx_angle, rx_angle) pairs where signal power detected above threshold.
    """
    c = 3e8
    wavelength = c / freq_hz
    tx_signal = steering_vector_3d(np.deg2rad(true_dir_deg), M, d, wavelength)
    detected_pairs = []

    for tx_ang in tx_angles_deg:
        tx_sv = steering_vector_3d(np.deg2rad(tx_ang), M, d, wavelength)
        # Molecular absorption attenuation factor for Tx side
        tx_power = apply_molecular_absorption(1.0, molecular_abs, distance)

        for rx_ang in rx_angles_deg:
            rx_sv = steering_vector_3d(np.deg2rad(rx_ang), M, d, wavelength)
            # Received signal projection
            rx_signal = np.vdot(rx_sv, tx_signal) * tx_power
            power = np.abs(rx_signal)

            # Detection check (normalized by M for sensitivity)
            if power > threshold * M:
                detected_pairs.append((tx_ang, rx_ang))
    return detected_pairs

def two_step_aoa_algorithm(true_dir_deg,
                           M=16,
                           d=0.5e-3,
                           num_sectors=6,
                           beams_per_sector=6,
                           freq_low=60e9,
                           freq_high=300e9,
                           true_aod_deg=None,
                           molecular_abs=0.0,
                           room_size=(10,10)):
    """
    Implements the two-step AoA/AoD estimation:
    Step 1: Coarse sector scanning at freq_low
    Step 2: Fine beam scanning at freq_high within detected coarse sectors
    
    Returns:
    - List of detected (fine_AoD, fine_AoA) angle pairs in degrees
    """
    if true_aod_deg is None:
        true_aod_deg = true_dir_deg  # If not specified, assume same as AoA

    distance = np.linalg.norm(room_size)  # Simplistic Tx-Rx distance for absorption loss

    sector_width = 180 / num_sectors
    # Coarse sectors centers
    sector_centers = np.linspace(sector_width/2, 180 - sector_width/2, num_sectors)

    # Step 1: Rough coarse scanning at low frequency
    # Tx transmits omni-directionally over coarse sectors, Rx scans coarse sectors
    coarse_12 = transmit_and_listen(sector_centers, sector_centers, freq_low, true_dir_deg, M, d, molecular_abs, distance)

    # Reverse roles for confirmation
    confirmed_sectors = []
    for (s1, s2) in coarse_12:
        coarse_21 = transmit_and_listen([s2], [s1], freq_low, true_aod_deg, M, d, molecular_abs, distance)
        if coarse_21:
            confirmed_sectors.append((s1, s2))

    if not confirmed_sectors:
        return []  # no detection

    # Step 2: Fine scanning at high frequency inside confirmed coarse sectors
    fine_angle_pairs = []
    for (coarse_AoD, coarse_AoA) in confirmed_sectors:
        beams_tx = np.linspace(coarse_AoD - sector_width/2, coarse_AoD + sector_width/2, beams_per_sector)
        beams_rx = np.linspace(coarse_AoA - sector_width/2, coarse_AoA + sector_width/2, beams_per_sector)

        # Scan all beam pairs
        for btx in beams_tx:
            for brx in beams_rx:
                detected = transmit_and_listen([btx], [brx], freq_high, true_dir_deg, M, d, molecular_abs, distance)
                if detected:
                    fine_angle_pairs.append((btx, brx))

    return fine_angle_pairs
