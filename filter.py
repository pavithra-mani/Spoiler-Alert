#IRI Proxy & MKT Calculation
from scipy.signal import butter, lfilter
import numpy as np

# Arrhenius constants for MKT calculation
Ea = 83.14  # Activation Energy for microbial growth (kJ/mol)
R = 8.314  # Universal Gas Constant (J/mol·K)
SENSOR_HZ = 50 # Example sampling frequency in Hz

def get_iri_proxy(accel_z_series):
    # 1. Bandpass Filter Design (e.g., 0.5 Hz to 20 Hz)
    b, a = butter(4, [0.5, 20], btype='band', fs=SENSOR_HZ, analog=False)
    filtered_z = lfilter(b, a, accel_z_series)
    
    # 2. Calculate RMS (Kinematic Stress Index)
    ks_index = np.sqrt(np.mean(filtered_z**2))
    
    # 3. Simple scaling to estimate IRI 
    iri_proxy = 1.5 * ks_index + 1.0  
    return iri_proxy

def calculate_mkt_stress(temp_series_kelvin):
    # Mean Kinetic Temperature calculation based on integral kinetics
    mkt = (Ea / R) / np.mean(np.exp(-Ea / (R * temp_series_kelvin)))
    return mkt
