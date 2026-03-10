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

    if len(parts) >= 3:
        return int(parts[-2])
    else:
        return int(parts[-1])


def run_test(dataset_folder, output_csv, datatype):

    results = []

    max_size_for_insertion = 10000

    files = [f for f in os.listdir(dataset_folder) if f.endswith(".txt")]
    files.sort(key=get_size_from_filename)

    for file in files:

        path = os.path.join(dataset_folder, file)

        size = get_size_from_filename(file)

        if size > max_size_for_insertion:
            print(f"SKIP {file} -> size prea mare pentru Insertion Sort")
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
        insertion_sort(test_data)
        end = time.perf_counter()

        elapsed = end - start

        print(f"DONE {file} -> {elapsed:.15f} sec")

        results.append([file, len(data), f"{elapsed:.15f}"])

    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "size", "time_seconds"])
        writer.writerows(results)


os.makedirs("insertion_sort_results", exist_ok=True)


run_test(
    "datasets",
    "insertion_sort_results/integers_results.csv",
    "int"
)

run_test(
    "datasets_float",
    "insertion_sort_results/floats_results.csv",
    "float"
)

run_test(
    "datasets_char",
    "insertion_sort_results/chars_results.csv",
    "char"
)

print("All Insertion Sort results saved.")