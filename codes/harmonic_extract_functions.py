import numpy as np
import matplotlib.pyplot as plt

fs = 1000  # частота дискретизации
t = np.linspace(0, 1, fs, endpoint=False)  # временная ось

frequencies = [5, 20, 50]  # список частот

"""Рисует гармонические сигналы и их сумму"""
signals = []
plt.figure(figsize=(12, 8))

# Рисуем отдельные гармоники
for idx, freq in enumerate(frequencies, start=1):
    signal = np.sin(2 * np.pi * freq * t)
    signals.append(signal)

    plt.subplot(len(frequencies) + 1, 1, idx)
    plt.plot(t, signal)
    plt.title(f"Гармонический сигнал {freq} Гц")
    plt.xlabel("Время [с]")
    plt.ylabel("Амплитуда")

# Суммарный сигнал
signal_sum = np.sum(signals, axis=0)
plt.subplot(len(frequencies) + 1, 1, len(frequencies) + 1)
plt.plot(t, signal_sum)
plt.title("Суммарный сигнал")
plt.xlabel("Время [с]")
plt.ylabel("Амплитуда")

plt.tight_layout()
plt.show()
