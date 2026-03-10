import os
import time
import csv


def bubble_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break


def get_size_from_filename(filename):
    name = filename.replace(".txt", "")
    parts = name.split("_")
    return int(parts[-1])


folder = "datasets"
results = []

max_size_for_bubble = 10000

files = [f for f in os.listdir(folder) if f.endswith(".txt")]
files.sort(key=get_size_from_filename)

for file in files:
    path = os.path.join(folder, file)

    size = get_size_from_filename(file)

    if size > max_size_for_bubble:
        print(f"SKIP {file} -> size prea mare pentru Bubble Sort")
        continue

    print(f"Processing {file} ...")

    with open(path, "r") as f:
        data = [int(line.strip()) for line in f]

    test_data = data.copy()

    start = time.perf_counter()
    bubble_sort(test_data)
    end = time.perf_counter()

    elapsed = end - start

    print(f"DONE {file} -> {elapsed:.5f} sec")

    results.append([file, len(data), f"{elapsed:.5f}"])


with open("results/bubble_sort_results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "size", "time_seconds"])
    writer.writerows(results)

print("Results saved to bubble_sort_results.csv")