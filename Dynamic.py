import ctypes
import matplotlib.pyplot as plt


class DynamicArray:
    def __init__(self, initial_capacity=1, growth_factor= 1 + 5/10):
        self._n = 0
        self._capacity = initial_capacity
        self._A = self._make_array(self._capacity)
        self.resize_count = 0
        self.growth_factor = growth_factor

    def __len__(self):
        return self._n

    def _make_array(self, c):
        return (c * ctypes.py_object)()

    def _resize(self, new_cap):
        B = self._make_array(int(new_cap))
        for i in range(self._n):
            B[i] = self._A[i]
        self._A = B
        self._capacity = int(new_cap)
        self.resize_count += 1

    def append(self, obj):
        if self._n == self._capacity:
            new_capacity = int(self._capacity * self.growth_factor)
            if new_capacity <= self._capacity:
                new_capacity = self._capacity + 1
            self._resize(new_capacity)

        self._A[self._n] = obj
        self._n += 1


if __name__ == "__main__":
    elements_checks = [1, 100, 1000, 10000, 100000]
    growth_factors = [1.2, 1.5, 2.0]

    # Дані для графіків
    resize_data = {gf: [] for gf in growth_factors}
    wasted_data = {gf: [] for gf in growth_factors}

    for gf in growth_factors:
        for num in elements_checks:
            arr = DynamicArray(initial_capacity=1, growth_factor=gf)
            for i in range(num):
                arr.append(i)

            resize_data[gf].append(arr.resize_count)
            wasted_data[gf].append(arr._capacity - arr._n)
    
    # Графік кількості ресайзів
    plt.figure()
    for gf in growth_factors:
        plt.plot(elements_checks, resize_data[gf], marker='o', label=f"gf={gf}")

    plt.xscale("log")
    plt.xlabel("Number of elements")
    plt.ylabel("Resize count")
    plt.title("Resize count vs Number of elements")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Графік витраченої пам'яті
    plt.figure()
    for gf in growth_factors:
        plt.plot(elements_checks, wasted_data[gf], marker='o', label=f"gf={gf}")

    plt.xscale("log")
    plt.xlabel("Number of elements")
    plt.ylabel("Wasted memory")
    plt.title("Wasted memory vs Number of elements")
    plt.legend()
    plt.grid(True)
    plt.show()
    # Графік 100000 елементів, різні initial_capacity
    initial_caps = [8, 32, 128]
    for gf in growth_factors:
        resize_counts = []
        wasted_memories = []

        for cap in initial_caps:
            arr = DynamicArray(initial_capacity=cap, growth_factor=gf)
            for i in range(100000):
                arr.append(i)

            resize_counts.append(arr.resize_count)
            wasted_memories.append(arr._capacity - arr._n)
        plt.figure()
        plt.plot(initial_caps, resize_counts, marker='o')
        plt.xlabel("Initial capacity")
        plt.ylabel("Resize count")
        plt.title(f"Resize count (gf={gf}, n=100000)")
        plt.grid(True)
        plt.show()

        plt.figure()
        plt.plot(initial_caps, wasted_memories, marker='o')
        plt.xlabel("Initial capacity")
        plt.ylabel("Wasted memory")
        plt.title(f"Wasted memory (gf={gf}, n=100000)")
        plt.grid(True)
        plt.show()
