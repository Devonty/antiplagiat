from difflib import SequenceMatcher
from algorithms.AnalyzerInterface import AnalyzerInterface
import re

from helpers.Normalizer import Normalizer


class TextAnalyzer(AnalyzerInterface):
    """
    Простейший анализатор: текстовое сравнение исходников
    Используем SequenceMatcher (похож на Левенштейна, но быстрее).
    """

    def analyze(self, filepath1: str, filepath2: str) -> float:
        normalizer = Normalizer()

        filepath1_cash_path = normalizer.normalize(filepath1)
        filepath2_cash_path = normalizer.normalize(filepath2)

        code1 = normalizer.loadStrCash(filepath1_cash_path)
        code2 = normalizer.loadStrCash(filepath2_cash_path)

        return SequenceMatcher(None, code1, code2).ratio()

    def getName(self) -> str:
        return 'По тексту'