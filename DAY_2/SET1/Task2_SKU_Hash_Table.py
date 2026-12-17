import random
from time import perf_counter


class ChainedHashTable:
    def __init__(self, size=8):
        if size <= 0:
            raise ValueError("Size must be positive")
        self.buckets = [[] for _ in range(size)]
        self.count = 0

    def index(self, key):
        number = 0
        for char in key:
            number = (number * 31 + ord(char)) & 0xffffffff
        return number % len(self.buckets)

    def put(self, key, value):
        bucket = self.buckets[self.index(key)]
        for i, (stored, _) in enumerate(bucket):
            if key == stored:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.count += 1
        if self.count > 0.75 * len(self.buckets):
            self.resize()

    def resize(self):
        old = self.buckets
        self.buckets = [[] for _ in range(2 * len(old))]
        for bucket in old:
            for key, value in bucket:
                self.buckets[self.index(key)].append((key, value))

    def get(self, key):
        for stored, value in self.buckets[self.index(key)]:
            if stored == key:
                return value
        return None


def main():
    demo = ChainedHashTable(16)
    for sku, product in [("SKU-A101", "Kettle"), ("SKU-B201", "Toaster"),
                         ("SKU-C305", "Mixer")]:
        demo.put(sku, product)
        print(sku, "bucket", demo.index(sku))
    collision = demo.index("SKU-A101")
    print("Collision bucket:", demo.buckets[collision])
    print("Both retrievable:", demo.get("SKU-A101"), demo.get("SKU-B201"))

    own, builtin = ChainedHashTable(), {}
    skus = [f"SKU-{i:06d}" for i in range(100000)]
    for sku in skus:
        own.put(sku, "Item " + sku)
        builtin[sku] = "Item " + sku
    rng = random.Random(11)
    queries = [rng.choice(skus) for _ in range(100000)]
    start = perf_counter()
    a = [own.get(sku) for sku in queries]
    print(f"Chained table: {perf_counter() - start:.4f}s")
    start = perf_counter()
    b = [builtin.get(sku) for sku in queries]
    print(f"Python dictionary: {perf_counter() - start:.4f}s")
    print("100,000 SKUs, 100,000 queries")
    print("Same results:", a == b)
    print("Longest chain:", max(map(len, own.buckets)))
    print("Average O(1) lookup, worst O(n), O(n) storage.")


if __name__ == "__main__":
    main()
