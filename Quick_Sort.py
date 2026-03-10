import os
import time
import csv


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = []
    middle = []
    right = []

    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)

    return quick_sort(left) + middle + quick_sort(right)


def get_size_from_filename(filename):
    name = filename.replace(".txt", "")
    parts = name.split("_")
    return int(parts[-1])


folder = "datasets"
results = []

max_size_for_quick = 5000000

files = [f for f in os.listdir(folder) if f.endswith(".txt")]
files.sort(key=get_size_from_filename)

for file in files:
    path = os.path.join(folder, file)

    size = get_size_from_filename(file)

    if size > max_size_for_quick:
        print(f"SKIP {file} -> size prea mare pentru Quick Sort")
        continue

    print(f"Processing {file} ...")

    with open(path, "r") as f:
        data = [int(line.strip()) for line in f]

    test_data = data.copy()

    start = time.perf_counter()
    sorted_data = quick_sort(test_data)
    end = time.perf_counter()

    elapsed = end - start

    print(f"DONE {file} -> {elapsed:.5f} sec")

    results.append([file, len(data), f"{elapsed:.5f}"])


with open("results/quick_sort_results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "size", "time_seconds"])
    writer.writerows(results)

print("Results saved to quick_sort_results.csv")