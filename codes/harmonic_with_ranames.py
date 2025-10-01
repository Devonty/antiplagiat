import numpy as np
import matplotlib.pyplot as plt


def calculate_data(frequency, timeline):
    """Генерация гармонического сигнала заданной частоты"""
    return np.sin(2 * np.pi * frequency * timeline)


def build_visual(frequencies, timeline):
    """Рисует гармонические сигналы и их сумму"""
    signals = []
    plt.figure(figsize=(12, 8))

    # Рисуем отдельные гармоники
    for index, frequency in enumerate(frequencies, start=1):
        signal = calculate_data(frequency, timeline)
        signals.append(signal)

        plt.subplot(len(frequencies) + 1, 1, index)
        plt.plot(timeline, signal)
        plt.title(f"Гармонический сигнал {frequency} Гц")
        plt.xlabel("Время [с]")
        plt.ylabel("Амплитуда")

    # Суммарный сигнал
    signal_sum = np.sum(signals, axis=0)
    plt.subplot(len(frequencies) + 1, 1, len(frequencies) + 1)
    plt.plot(timeline, signal_sum)
    plt.title("Суммарный сигнал")
    plt.xlabel("Время [с]")
    plt.ylabel("Амплитуда")

    plt.tight_layout()
    plt.show()


def main():
    frequency = 1000  # частота дискретизации
    timeline = np.linspace(0, 1, frequency, endpoint=False)  # временная ось

    frequency_list = [5, 20, 50]  # список частот
    build_visual(frequency_list, timeline)


if __name__ == "__main__":
    main()
