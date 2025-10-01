import ast

import zss

from helpers.CacheHelper import CacheHelper
from helpers.Normalizer import Normalizer
from algorithms.AnalyzerInterface import AnalyzerInterface


class ASTAnalyzer(AnalyzerInterface):
    """
    Анализатор на основе AST.
    Сравнивает структуру кода через абстрактное синтаксическое дерево.
    """

    def __init__(self):
        self.cache_helper = CacheHelper()
        self.normalizer = Normalizer()

    def _ast_to_tree(self, node):
        # Превращаем AST в структуру, понятную zss
        children = [self._ast_to_tree(child) for child in ast.iter_child_nodes(node)]
        return zss.Node(type(node).__name__, children=children)

    def analyze(self, filepath1: str, filepath2: str) -> float:
        code1, tree1 = self._get_code_and_tree(filepath1)
        code2, tree2 = self._get_code_and_tree(filepath2)

        distance = zss.distance(
            tree1, tree2,
            get_children=lambda n: n.children,
            insert_cost=lambda n: 1,
            remove_cost=lambda n: 1,
            update_cost=lambda a, b: 0 if a.label == b.label else 1
        )

        # Сходимость от 0 (идентично) до 1 (максимально различно)
        max_len = max(len(list(ast.walk(ast.parse(code1)))), len(list(ast.walk(ast.parse(code2)))))
        similarity = 1 - distance / max_len
        return similarity

    def getName(self) -> str:
        return "AST-based"

    def _get_code_and_tree(self, filepath):

        if self.cache_helper.hasCache(filepath, 'tree'):
            return self.cache_helper.loadCache(filepath, 'tree')

        if self.cache_helper.hasCache(filepath, 'str'):
            code = self.cache_helper.loadCache(filepath, 'str')
        else:
            code = self.normalizer.loadStrCash(self.normalizer.normalize(filepath))
            self.cache_helper.putCache(filepath, 'str', code)

        tree = self._ast_to_tree(ast.parse(code))
        data = [code, tree]
        self.cache_helper.putCache(filepath, 'tree', data)

        return data