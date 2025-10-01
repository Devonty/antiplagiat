from algorithms.AnalyzerInterface import AnalyzerInterface
import Levenshtein
from helpers.Normalizer import Normalizer


class TokenAnalyzer(AnalyzerInterface):
    """
    Токен-базированный анализатор.
    Берём токены Python и сравниваем последовательности.
    """

    def analyze(self, filepath1: str, filepath2: str) -> float:
        normalizer = Normalizer()

        filepath1_cash_path = normalizer.normalize(filepath1)
        filepath2_cash_path = normalizer.normalize(filepath2)

        tokens1 = normalizer.loadTokenCash(filepath1_cash_path)
        tokens2 = normalizer.loadTokenCash(filepath2_cash_path)

        # Конвертируем список токенов в строку через пробел
        s1 = " ".join(map(str, tokens1))
        s2 = " ".join(map(str, tokens2))

        # Вычисляем Levenshtein distance
        distance = Levenshtein.distance(s1, s2)
        max_len = max(len(s1), len(s2))

        similarity = 1 - distance / max_len if max_len > 0 else 1.0
        return similarity

    def getName(self) -> str:
        return 'По токенам'