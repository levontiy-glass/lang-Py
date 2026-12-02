import unittest
from main import gen_bin_tree

class TestGenBinTree(unittest.TestCase):
    
    def test_default_parameters(self):
        result = gen_bin_tree(height=1, root=2)
        self.assertEqual(result["value"], 2)
        self.assertEqual(result["left"]["value"], 6) 
        self.assertEqual(result["right"]["value"], 6)

    def test_custom_functions_and_height(self):
        result = gen_bin_tree(
            height=2, 
            root=10, 
            left_leaf=lambda x: x + 1, 
            right_leaf=lambda x: x - 1
        )
        self.assertEqual(result["value"], 10)
        self.assertEqual(result["left"]["value"], 11)
        self.assertEqual(result["left"]["left"]["value"], 12)
        self.assertEqual(result["right"]["value"], 9)
        self.assertEqual(result["right"]["right"]["value"], 8)

    def test_zero_height(self):
        result = gen_bin_tree(height=0, root=5)
        self.assertEqual(result, {"value": 5, "left": {}, "right": {}})

    def test_no_trailing_spaces_in_keys(self):
        result = gen_bin_tree(height=1, root=1)
        self.assertIn("value", result)
        self.assertIn("left", result)
        self.assertIn("right", result)
        self.assertNotIn("value ", result) 

if __name__ == "__main__":
    unittest.main(argv=[''], verbosity=2, exit=False)