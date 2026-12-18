import unittest
from main import (
    gen_bin_tree_recursive,
    gen_bin_tree_recursive_memo,
    gen_bin_tree_iterative_memo,
    gen_bin_tree_recursive_lru,
    memoize,
    V13_ROOT, V13_LEFT, V13_RIGHT
)

class TestBinTreeMemoization(unittest.TestCase):

    def test_memoized_equals_non_memoized(self):
        """Мемоизованные версии строят то же дерево, что и немемоизованные."""
        h, root = 4, 5
        l_func = lambda x: x * 2
        r_func = lambda x: x + 3

        expected = gen_bin_tree_recursive(h, root, l_func, r_func)
        
        res_rec_memo = gen_bin_tree_recursive_memo(h, root, l_func, r_func)
        res_iter_memo = gen_bin_tree_iterative_memo(h, root, l_func, r_func)
        res_lru = gen_bin_tree_recursive_lru(h, root, l_func, r_func)

        self.assertEqual(expected, res_rec_memo)
        self.assertEqual(expected, res_iter_memo)
        self.assertEqual(expected, res_lru)

    def test_memoize_decorator_hits_and_misses(self):
        """Декоратор memoize действительно не вызывает функцию повторно для тех же аргументов."""
        call_count = 0
        
        @memoize
        def dummy_func(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        dummy_func(5)
        self.assertEqual(call_count, 1)
        self.assertEqual(dummy_func.cache_info(), "hits=0, misses=1, size=1")
        dummy_func(5)
        self.assertEqual(call_count, 1)
        self.assertEqual(dummy_func.cache_info(), "hits=1, misses=1, size=1")
        
        dummy_func.cache_clear()
        self.assertEqual(dummy_func.cache_info(), "hits=0, misses=0, size=0")

    def test_shared_nodes_in_memoized_tree(self):
        tree = gen_bin_tree_recursive_memo(height=3, root=V13_ROOT, left_leaf=V13_LEFT, right_leaf=V13_RIGHT)
        
        left_right_node = tree["left"]["right"]
        right_left_node = tree["right"]["left"]
        
        self.assertIs(left_right_node, right_left_node)
        
        left_right_node["value"] = 999
        self.assertEqual(right_left_node["value"], 999)

    def test_memoize_preserves_metadata(self):
        """Декоратор memoize сохраняет __name__ и __doc__ исходной функции."""
        self.assertEqual(gen_bin_tree_recursive_memo.__name__, "gen_bin_tree_recursive_memo")
        self.assertIn("Рекурсивная генерация дерева с кэшированием", gen_bin_tree_recursive_memo.__doc__)

if __name__ == "__main__":
    unittest.main(argv=[''], verbosity=2, exit=False)