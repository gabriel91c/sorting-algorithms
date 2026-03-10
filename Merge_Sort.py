import os
import time
import csv


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def get_size_from_filename(filename):
    name = filename.replace(".txt", "")
    parts = name.split("_")

    if len(parts) >= 3:
        return int(parts[-2])
    else:
        return int(parts[-1])


def run_test(dataset_folder, output_csv, datatype):
    results = []

    max_size_for_merge = 5000000

    files = [f for f in os.listdir(dataset_folder) if f.endswith(".txt")]
    files.sort(key=get_size_from_filename)

    for file in files:

        path = os.path.join(dataset_folder, file)

        size = get_size_from_filename(file)

        if size > max_size_for_merge:
            print(f"SKIP {file} -> size prea mare pentru Merge Sort")
            continue

        print(f"Processing {file} ...")

        with open(path, "r") as f:

            if datatype == "int":
                data = [int(line.strip()) for line in f]

            elif datatype == "float":
                data = [float(line.strip()) for line in f]

            elif datatype == "char":
                data = [line.strip() for line in f]

        test_data = data.copy()

        start = time.perf_counter()
        sorted_data = merge_sort(test_data)
        end = time.perf_counter()

        elapsed = end - start

        print(f"DONE {file} -> {elapsed:.15f} sec")

        results.append([file, len(data), f"{elapsed:.15f}"])

    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "size", "time_seconds"])
        writer.writerows(results)


os.makedirs("merge_sort_results", exist_ok=True)

run_test(
    "datasets",
    "merge_sort_results/integers_results.csv",
    "int"
)

run_test(
    "datasets_float",
    "merge_sort_results/floats_results.csv",
    "float"
)

run_test(
    "datasets_char",
    "merge_sort_results/chars_results.csv",
    "char"
)

print("All Merge Sort results saved.")