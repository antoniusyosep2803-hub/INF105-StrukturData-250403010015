"""Pengujian otomatis untuk praktikum_10.py."""

import unittest

from praktikum_10 import (
    BSTNode,
    BinarySearchTree,
    left_rotate,
    right_rotate,
)


class TestBSTAndAVL(unittest.TestCase):
    def setUp(self):
        self.bst = BinarySearchTree()
        for value in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(value)

    def test_insert_and_inorder(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        self.assertTrue(self.bst.search(40))
        self.assertTrue(self.bst.search(80))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        self.bst.delete(20)  # Daun / 0 anak.
        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

        self.bst.delete(30)  # Satu anak (40).
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

        self.bst.delete(50)  # Dua anak; successor adalah 60.
        self.assertEqual(self.bst.root.key, 60)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80]
        )

    def test_skewed_vs_balanced_height(self):
        skewed = BinarySearchTree()
        for value in [10, 20, 30, 40]:
            skewed.insert(value)
        self.assertEqual(skewed.get_height(skewed.root), 3)
        self.assertEqual(skewed.get_balance_factor(skewed.root), -3)

        balanced = BinarySearchTree()
        for value in [40, 20, 60, 10, 30, 50, 70]:
            balanced.insert(value)
        self.assertEqual(balanced.get_height(balanced.root), 2)
        self.assertEqual(balanced.get_balance_factor(balanced.root), 0)

    def test_right_rotation_ll(self):
        root = BSTNode(30)
        root.left = BSTNode(20)
        root.left.left = BSTNode(10)

        new_root = right_rotate(root)
        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

    def test_left_rotation_rr(self):
        root = BSTNode(10)
        root.right = BSTNode(20)
        root.right.right = BSTNode(30)

        new_root = left_rotate(root)
        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)


if __name__ == "__main__":
    unittest.main()
