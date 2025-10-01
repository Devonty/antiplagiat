import hashlib
import io
import os
import pickle
import tokenize


class Normalizer:
    def get_cache_path(self, filepath: str) -> str:
        filename = os.path.basename(filepath)
        filepath_hash = hashlib.md5(filepath.encode()).hexdigest()
        cache_path = f"{filepath_hash}_{filename}.pkl"
        os.makedirs("runtime", exist_ok=True)

        return cache_path

    def loadTokenCash(self, cache_path):
        token_cash = os.path.join("runtime", f'token_{cache_path}')
        with open(token_cash, "rb") as f:
            return pickle.load(f)

    def loadStrCash(self, cache_path):
        str_cash = os.path.join("runtime", f'str_{cache_path}')
        with open(str_cash, "rb") as f:
            return pickle.load(f)

    def normalize(self, filepath: str) -> str:
        cache_path = self.get_cache_path(filepath)

        str_cash = os.path.join("runtime", f'str_{cache_path}')
        token_cash = os.path.join("runtime", f'token_{cache_path}')
        # Проверяем кэш
        if os.path.exists(str_cash) and os.path.exists(token_cash):
            print(f'Загрузка из кэша для {cache_path}')
            return cache_path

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

        # Сохраняем в кэш
        with open(os.path.join("runtime", f'str_{cache_path}'), "wb") as f:
            pickle.dump(normalized, f)
            print(f"Создан кэш: str_{cache_path}")

        # Сохраняем в кэш
        with open(os.path.join("runtime", f'token_{cache_path}'), "wb") as f:
            result_tokens = [x[0] for x in result_tokens]
            pickle.dump(result_tokens, f)
            print(f"Создан кэш: token_{cache_path}")

        return cache_path
