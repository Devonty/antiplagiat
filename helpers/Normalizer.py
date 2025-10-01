import hashlib
import io
import os
import pickle
import tokenize

from helpers.CacheHelper import CacheHelper


class Normalizer:

    def __init__(self):
        self.cache_helper = CacheHelper()

    def get_cache_path(self, filepath: str) -> str:
        filename = os.path.basename(filepath)
        filepath_hash = hashlib.md5(filepath.encode()).hexdigest()
        cache_path = f"{filepath_hash}_{filename}.pkl"
        os.makedirs("runtime", exist_ok=True)

        return cache_path

    def loadStrCash(self, cash_path):
        return self.cache_helper.loadCache(cash_path, 'str')

    def loadTokenCash(self, cash_path):
        return self.cache_helper.loadCache(cash_path, 'token')

    def normalize(self, filepath: str) -> str:
        # Проверяем кэш
        if self.cache_helper.hasCache(filepath, 'str') and self.cache_helper.hasCache(filepath, 'token'):
            return filepath

        with open(filepath, "r", encoding="utf-8") as f:
            code = f.read()

        result_tokens = []

        for toknum, tokval, _, _, _ in tokenize.generate_tokens(io.StringIO(code).readline):
            # Убираем комментарии
            if toknum == tokenize.COMMENT:
                continue

            # Убираем docstring (тройные кавычки)
            if toknum == tokenize.STRING:
                if (tokval.startswith('"""') and tokval.endswith('"""')) or \
                   (tokval.startswith("'''") and tokval.endswith("'''")):
                    continue

            # Оставляем все остальное
            result_tokens.append((toknum, tokval))

        # Восстанавливаем код с помощью untokenize
        normalized = tokenize.untokenize(result_tokens)

        # Убираем абсолютно все пустые строки
        lines = normalized.splitlines()
        cleaned_lines = [line.rstrip() for line in lines if line.strip() != ""]
        normalized = "\n".join(cleaned_lines)

        self.cache_helper.putCache(filepath, 'str', normalized)
        self.cache_helper.putCache(filepath, 'token', [x[0] for x in result_tokens])

        return filepath

