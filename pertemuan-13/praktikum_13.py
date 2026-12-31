"""Praktikum 13 - Hash Table (INF105 Struktur Data)."""


class HashNode:
    """Simpul Linked List untuk resolusi kolisi Separate Chaining."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTableChaining:
    """Implementasi Hash Table dengan resolusi kolisi Separate Chaining."""

    def __init__(self, capacity=7):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def _hash(self, key):
        """Fungsi hash deterministik untuk kunci bertipe int atau str."""
        if isinstance(key, int):
            return key % self.capacity
        # Polynomial rolling sederhana untuk string
        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity
        return total

    def put(self, key, value):
        """Menyisipkan atau memperbarui pasangan key-value."""
        index = self._hash(key)
        current = self.buckets[index]

        # Perbarui nilai jika key sudah ada
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        # Jika belum ada, sisipkan di head bucket
        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self._size += 1

    def get(self, key):
        """Mengembalikan nilai berdasarkan key, atau None."""
        current = self.buckets[self._hash(key)]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def delete(self, key):
        """Menghapus pasangan key-value dari bucket."""
        index = self._hash(key)
        current = self.buckets[index]
        prev = None
        while current is not None:
            if current.key == key:
                if prev is None:
                    self.buckets[index] = current.next
                else:
                    prev.next = current.next
                self._size -= 1
                return True
            prev = current
            current = current.next
        return False


class HashTableLinearProbing:
    """Hash Table dengan Open Addressing (Linear Probing) dan Rehashing."""

    _DELETED = object()  # Tombstone: penanda slot bekas dihapus

    def __init__(self, capacity=7, max_load_factor=0.7):
        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def load_factor(self):
        """Menghitung load factor (alpha = n / m)."""
        return self._size / self.capacity

    def _hash(self, key):
        """Fungsi hash deterministik untuk kunci bertipe int atau str."""
        if isinstance(key, int):
            return key % self.capacity
        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity
        return total

    def _rehash(self, new_capacity):
        """Memperbesar tabel dan memetakan ulang seluruh kunci aktif."""
        old_keys = self.keys
        old_values = self.values
        self.capacity = new_capacity
        self.keys = [None] * new_capacity
        self.values = [None] * new_capacity
        self._size = 0

        for k, v in zip(old_keys, old_values):
            if k is not None and k is not self._DELETED:
                self.put(k, v)

    def put(self, key, value):
        """Menyisipkan pasangan key-value menggunakan Linear Probing."""
        if (self._size + 1) / self.capacity > self.max_load_factor:
            self._rehash(self.capacity * 2)

        index = self._hash(key)
        first_deleted_idx = None

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key == key:
                self.values[probe_idx] = value
                return

            if current_key is self._DELETED and first_deleted_idx is None:
                first_deleted_idx = probe_idx

            if current_key is None:
                if first_deleted_idx is None:
                    first_deleted_idx = probe_idx
                break

        # Berlaku juga saat tidak ada slot None, hanya tombstone
        if first_deleted_idx is None:
            self._rehash(self.capacity * 2)
            self.put(key, value)
            return

        self.keys[first_deleted_idx] = key
        self.values[first_deleted_idx] = value
        self._size += 1

    def get(self, key):
        """Mencari nilai berdasarkan key tanpa terputus oleh tombstone."""
        index = self._hash(key)
        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]
            if current_key is None:
                return None
            if current_key == key:
                return self.values[probe_idx]
        return None

    def delete(self, key):
        """Menghapus kunci dengan penanda _DELETED."""
        index = self._hash(key)
        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]
            if current_key is None:
                return False
            if current_key == key:
                self.keys[probe_idx] = self._DELETED
                self.values[probe_idx] = None
                self._size -= 1
                return True
        return False


if __name__ == "__main__":
    print("== Tugas 1: Separate Chaining ==")
    hc = HashTableChaining(capacity=7)
    for k in [10, 24, 17, 18, 31]:
        hc.put(k, f"val-{k}")
    for i, node in enumerate(hc.buckets):
        chain = []
        while node is not None:
            chain.append(node.key)
            node = node.next
        print(f"Bucket {i}: {chain}")

    print("\n== Tugas 2: Linear Probing ==")
    ht = HashTableLinearProbing(capacity=7, max_load_factor=1.0)
    for k in [10, 24, 17, 18, 31]:
        ht.put(k, f"val-{k}")
    print(ht.keys)

    print("\n== Tugas 3: Rehashing Otomatis ==")
    ht_auto = HashTableLinearProbing(capacity=7, max_load_factor=0.7)
    for k in range(1, 11):
        ht_auto.put(k, k * 10)
        print(f"Sisip ke-{k:2}: capacity={ht_auto.capacity:2}, "
              f"load_factor={ht_auto.load_factor():.3f}")