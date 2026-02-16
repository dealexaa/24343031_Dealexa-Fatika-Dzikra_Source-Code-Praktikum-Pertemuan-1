#24343031_DEALEXA FATIKA DZIKRA

import numpy as np
import matplotlib.pyplot as plt

def simulate_digitization(analog_function, sampling_rate, quantization_levels):
    """
    analog_function: fungsi kontinu (misalnya lambda x: np.sin(x))
    sampling_rate: jumlah sampel
    quantization_levels: jumlah level kuantisasi
    """
    
    # 1️⃣ Buat sinyal kontinu
    x_cont = np.linspace(0, 2*np.pi, 1000)
    y_cont = analog_function(x_cont)
    
    # 2️⃣ Sampling
    x_sample = np.linspace(0, 2*np.pi, sampling_rate)
    y_sample = analog_function(x_sample)
    
    # 3️⃣ Quantization
    y_min, y_max = y_sample.min(), y_sample.max()
    q_step = (y_max - y_min) / quantization_levels
    
    y_quantized = np.round((y_sample - y_min) / q_step) * q_step + y_min
    
    # 4️⃣ Visualisasi
    plt.figure(figsize=(10,6))
    
    plt.plot(x_cont, y_cont, label="Analog Signal", linewidth=2)
    plt.stem(x_sample, y_quantized, linefmt='r-', markerfmt='ro', basefmt=" ")
    
    plt.title(f"Sampling = {sampling_rate}, Quantization = {quantization_levels} levels")
    plt.xlabel("x")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid(True)
    plt.show()


# 🔹 Contoh Pemakaian
simulate_digitization(
    analog_function=lambda x: np.sin(x),
    sampling_rate=20,
    quantization_levels=8
)
