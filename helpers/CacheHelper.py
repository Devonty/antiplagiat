import os
import pickle


class CacheHelper:
    def __init__(self, cache_folder='runtime'):
        self.cache_folder = cache_folder
        os.makedirs(self.cache_folder, exist_ok=True)

    def putCache(self, filepath: str, prefix: str, data) -> None:
        cashe_path = self._get_cache_path(filepath, prefix)
        with open(cashe_path, "wb") as f:
            print(f"Создан кэш: {cashe_path}")
            pickle.dump(data, f)

    def loadCache(self, filepath: str, prefix: str) -> str:
        cashe_path = self._get_cache_path(filepath, prefix)
        with open(cashe_path, "rb") as f:
            print(f"Загружен кэш: {cashe_path}")
            return pickle.load(f)

    def hasCache(self, filepath: str, prefix: str) -> bool:
        return os.path.exists(self._get_cache_path(filepath, prefix))

    def _get_cache_path(self, filepath: str, prefix: str):
        filename = os.path.basename(filepath)
        hash_code = hash(filename)
        return os.path.join(self.cache_folder, f'{prefix}_{hash_code}_{filename}.pkl')
