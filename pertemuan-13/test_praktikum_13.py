"""Pengujian otomatis Praktikum 13."""

import unittest

from praktikum_13 import HashTableChaining, HashTableLinearProbing


class TestHashTables(unittest.TestCase):
    """Menguji kedua implementasi Hash Table."""

    def test_chaining_collisions_and_delete(self):
        ht = HashTableChaining(capacity=7)
        for k in [10, 24, 17, 18, 31]:
            ht.put(k, f"val-{k}")
        self.assertEqual(len(ht), 5)
        self.assertEqual(ht.get(24), "val-24")
        self.assertEqual(ht.get(31), "val-31")
        self.assertTrue(ht.delete(24))
        self.assertIsNone(ht.get(24))
        self.assertEqual(ht.get(17), "val-17")

    def test_linear_probing_layout_and_tombstone(self):
        ht = HashTableLinearProbing(capacity=7, max_load_factor=1.0)
        for k in [10, 24, 17, 18, 31]:
            ht.put(k, f"val-{k}")
        # Tata letak akhir yang diharapkan
        self.assertEqual(ht.keys, [31, None, None, 10, 24, 17, 18])

        # Hapus 24 (tengah rantai) dan pastikan 17 tetap ditemukan
        self.assertTrue(ht.delete(24))
        self.assertIsNone(ht.get(24))
        self.assertEqual(ht.get(17), "val-17")
        self.assertEqual(ht.get(31), "val-31")

    def test_linear_probing_auto_rehash(self):
        ht = HashTableLinearProbing(capacity=7, max_load_factor=0.7)
        for k in range(1, 10):
            ht.put(k, k * 10)
        self.assertGreater(ht.capacity, 7)
        for k in range(1, 10):
            self.assertEqual(ht.get(k), k * 10)


if __name__ == "__main__":
    unittest.main()