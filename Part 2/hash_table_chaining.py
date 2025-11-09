import random

class HashTableChaining:
    """Hash Table implementation using chaining (linked lists in buckets)."""

    def __init__(self, m=8):
        # Initial number of buckets
        self.m = m
        self.n = 0
        self._choose_hash_params()
        self.buckets = [[] for _ in range(self.m)]

    def _choose_hash_params(self):
        # Large prime and random coefficients for universal hashing
        self.p = 2_147_483_647
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)

    def _hash(self, key):
        """Compute hash index using universal hashing formula."""
        if isinstance(key, int):
            k = key
        else:
            k = 0
            for ch in str(key):
                k = (k * 131 + ord(ch)) % self.p
        return ((self.a * k + self.b) % self.p) % self.m

    def _resize(self, new_m):
        """Resize hash table when load factor exceeds limits."""
        old_items = [(k, v) for bucket in self.buckets for (k, v) in bucket]
        self.m = max(8, new_m)
        self._choose_hash_params()
        self.buckets = [[] for _ in range(self.m)]
        self.n = 0
        for k, v in old_items:
            self.insert(k, v)

    def _maybe_resize(self):
        """Maintain load factor between 0.25 and 0.75."""
        load_factor = self.n / self.m
        if load_factor > 0.75:
            self._resize(self.m * 2)
        elif self.m > 8 and load_factor < 0.25:
            self._resize(self.m // 2)

    def insert(self, key, value):
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.n += 1
        self._maybe_resize()

    def search(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.n -= 1
                self._maybe_resize()
                return True
        return False

    def __repr__(self):
        return f"HashTable(m={self.m}, n={self.n}, buckets={self.buckets})"


if __name__ == "__main__":
    # Demonstration
    ht = HashTableChaining()
    print("Inserting sample keys...")
    ht.insert("Alice", 21)
    ht.insert("Bob", 35)
    ht.insert("Charlie", 28)
    print(ht)

    print("\nSearching for 'Alice':", ht.search("Alice"))
    print("Searching for 'Bob':", ht.search("Bob"))

    print("\nDeleting 'Bob'...")
    ht.delete("Bob")
    print(ht)

    print("\nFinal hash table state:")
    print(ht)
