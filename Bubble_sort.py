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
    return int(parts[-2]) if len(parts) > 2 else int(parts[-1])


def run_test(dataset_folder, output_csv, datatype):

    results = []

    max_size_for_bubble = 10000

    files = [f for f in os.listdir(dataset_folder) if f.endswith(".txt")]
    files.sort(key=get_size_from_filename)

    for file in files:

        path = os.path.join(dataset_folder, file)

        size = get_size_from_filename(file)

        if size > max_size_for_bubble:
            print(f"SKIP {file} -> size prea mare pentru Bubble Sort")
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
        bubble_sort(test_data)
        end = time.perf_counter()

        elapsed = end - start

        print(f"DONE {file} -> {elapsed:.15f} sec")

        results.append([file, len(data), f"{elapsed:.15f}"])

    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "size", "time_seconds"])
        writer.writerows(results)


os.makedirs("bubble_sort_results", exist_ok=True)

run_test(
    "datasets",
    "bubble_sort_results/integers_results.csv",
    "int"
)

run_test(
    "datasets_float",
    "bubble_sort_results/floats_results.csv",
    "float"
)

run_test(
    "datasets_char",
    "bubble_sort_results/chars_results.csv",
    "char"
)

print("All Bubble Sort results saved.")