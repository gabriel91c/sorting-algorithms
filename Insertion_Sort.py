import os
import time
import csv


def insertion_sort(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


def get_size_from_filename(filename):
    name = filename.replace(".txt", "")
    parts = name.split("_")
    return int(parts[-1])


folder = "datasets"
results = []

max_size_for_insertion = 10000

files = [f for f in os.listdir(folder) if f.endswith(".txt")]
files.sort(key=get_size_from_filename)

for file in files:
    path = os.path.join(folder, file)

    size = get_size_from_filename(file)

    if size > max_size_for_insertion:
        print(f"SKIP {file} -> size prea mare pentru Insertion Sort")
        continue

    print(f"Processing {file} ...")

    with open(path, "r") as f:
        data = [int(line.strip()) for line in f]

    test_data = data.copy()

    start = time.perf_counter()
    insertion_sort(test_data)
    end = time.perf_counter()

    elapsed = end - start

    print(f"DONE {file} -> {elapsed:.5f} sec")

    results.append([file, len(data), f"{elapsed:.5f}"])


with open("results/insertion_sort_results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "size", "time_seconds"])
    writer.writerows(results)

print("Results saved to insertion_sort_results.csv")