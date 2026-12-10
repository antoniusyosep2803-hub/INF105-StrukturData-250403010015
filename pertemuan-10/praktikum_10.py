"""Praktikum 10: Implementasi Binary Search Tree dan Simulasi Rotasi AVL."""


class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) kustom dari nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Menyisipkan kunci baru ke dalam BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari kunci dan mengembalikan True atau False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan kunci secara ascending dengan urutan L-N-R."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        """Mencari simpul terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Kasus 1: tidak memiliki anak; Kasus 2: hanya anak kanan.
            if node.left is None:
                return node.right
            # Kasus 2: hanya memiliki anak kiri.
            if node.right is None:
                return node.left

            # Kasus 3: dua anak, gunakan In-Order Successor.
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def get_height(self, node):
        """Menghitung tinggi dalam edge; pohon kosong memiliki tinggi -1."""
        if node is None:
            return -1
        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor: tinggi kiri dikurangi tinggi kanan."""
        if node is None:
            return 0
        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


def right_rotate(z):
    """Rotasi kanan tunggal untuk memperbaiki kasus Left-Left (LL)."""
    if z is None or z.left is None:
        return z
    y = z.left
    t3 = y.right
    y.right = z
    z.left = t3
    return y


def left_rotate(z):
    """Rotasi kiri tunggal untuk memperbaiki kasus Right-Right (RR)."""
    if z is None or z.right is None:
        return z
    y = z.right
    t2 = y.left
    y.left = z
    z.right = t2
    return y


def main():
    print("=== TUGAS 1: INSERT, SEARCH, DAN INORDER ===")
    bst = BinarySearchTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(value)
    print("Inorder:", bst.inorder_traversal())
    print("Cari 40:", bst.search(40))
    print("Cari 99:", bst.search(99))

    print("\n=== TUGAS 2: DELETE TIGA KASUS ===")
    bst.delete(20)
    print("Setelah hapus 20:", bst.inorder_traversal())
    bst.delete(30)
    print("Setelah hapus 30:", bst.inorder_traversal())
    bst.delete(50)
    print("Setelah hapus 50:", bst.inorder_traversal())
    print("Root baru:", bst.root.key)

    print("\n=== TUGAS 3: BALANCED VS SKEWED ===")
    balanced = BinarySearchTree()
    for value in [40, 20, 60, 10, 30, 50, 70]:
        balanced.insert(value)
    print(
        "Balanced - tinggi:", balanced.get_height(balanced.root),
        "| BF root:", balanced.get_balance_factor(balanced.root)
    )

    skewed = BinarySearchTree()
    for value in [10, 20, 30, 40, 50, 60, 70]:
        skewed.insert(value)
    print(
        "Skewed - tinggi:", skewed.get_height(skewed.root),
        "| BF root:", skewed.get_balance_factor(skewed.root)
    )

    # Contoh rotasi kiri pada rantai 10 -> 20 -> 30.
    root = BSTNode(10)
    root.right = BSTNode(20)
    root.right.right = BSTNode(30)
    print("Tinggi sebelum left rotation:", BinarySearchTree().get_height(root))
    root = left_rotate(root)
    print("Root setelah left rotation:", root.key)
    print("Tinggi setelah left rotation:", BinarySearchTree().get_height(root))


if __name__ == "__main__":
    main()
