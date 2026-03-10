import os
import time
import csv


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)


def get_size_from_filename(filename):
    name = filename.replace(".txt", "")
    parts = name.split("_")
    return int(parts[-1])


folder = "datasets"
results = []

max_size_for_heap = 5000000

files = [f for f in os.listdir(folder) if f.endswith(".txt")]
files.sort(key=get_size_from_filename)

for file in files:
    path = os.path.join(folder, file)

    size = get_size_from_filename(file)

    if size > max_size_for_heap:
        print(f"SKIP {file} -> size prea mare pentru Heap Sort")
        continue

    print(f"Processing {file} ...")

    with open(path, "r") as f:
        data = [int(line.strip()) for line in f]

    test_data = data.copy()

    start = time.perf_counter()
    heap_sort(test_data)
    end = time.perf_counter()

    elapsed = end - start

    print(f"DONE {file} -> {elapsed:.5f} sec")

    results.append([file, len(data), f"{elapsed:.5f}"])


with open("results/heap_sort_results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "size", "time_seconds"])
    writer.writerows(results)

print("Results saved to heap_sort_results.csv")