import os
import time
import csv
import random
import sys

sys.setrecursionlimit(1000000)


def quick_sort(arr, pivot_type):

    if len(arr) <= 1:
        return arr

    if pivot_type == "first":
        pivot = arr[0]

    elif pivot_type == "last":
        pivot = arr[-1]

    elif pivot_type == "random":
        pivot = random.choice(arr)

    elif pivot_type == "median":
        first = arr[0]
        middle = arr[len(arr)//2]
        last = arr[-1]
        pivot = sorted([first, middle, last])[1]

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

    return quick_sort(left, pivot_type) + middle + quick_sort(right, pivot_type)


def get_size_from_filename(filename):

    name = filename.replace(".txt", "")
    parts = name.split("_")

    if len(parts) >= 3:
        return int(parts[-2])
    else:
        return int(parts[-1])


def run_test(dataset_folder, output_csv, datatype, pivot_type):

    results = []

    max_size_for_quick = 50000

    files = [f for f in os.listdir(dataset_folder) if f.endswith(".txt")]
    files.sort(key=get_size_from_filename)

    for file in files:

        path = os.path.join(dataset_folder, file)

        size = get_size_from_filename(file)

        if size > max_size_for_quick:
            print(f"SKIP {file} -> size prea mare pentru Quick Sort")
            continue

        print(f"{pivot_type.upper()} PIVOT -> Processing {file}")

        with open(path, "r") as f:

            if datatype == "int":
                data = [int(line.strip()) for line in f]

            elif datatype == "float":
                data = [float(line.strip()) for line in f]

            elif datatype == "char":
                data = [line.strip() for line in f]

        test_data = data.copy()

        start = time.perf_counter()
        quick_sort(test_data, pivot_type)
        end = time.perf_counter()

        elapsed = end - start

        results.append([file, len(data), f"{elapsed:.15f}"])

    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "size", "time_seconds"])
        writer.writerows(results)


pivot_types = {
    "first": "first_pivot",
    "last": "last_pivot",
    "random": "random_pivot",
    "median": "median_pivot"
}

for pivot, folder_name in pivot_types.items():

    base_folder = f"quick_sort_results/{folder_name}"

    os.makedirs(base_folder, exist_ok=True)

    run_test(
        "datasets",
        f"{base_folder}/integers_results.csv",
        "int",
        pivot
    )

    run_test(
        "datasets_float",
        f"{base_folder}/floats_results.csv",
        "float",
        pivot
    )

    run_test(
        "datasets_char",
        f"{base_folder}/chars_results.csv",
        "char",
        pivot
    )

print("All Quick Sort pivot tests finished.")