import random
import os

OUTPUT_FOLDER = "datasets_float"

small_sizes = [20, 30, 50, 100]
medium_sizes = [1000, 10000, 50000]
large_sizes = [1000000]

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def save_stream(filename, generator):
    with open(filename, "w") as f:
        for value in generator:
            f.write(str(value) + "\n")


def random_float_generator(n):
    for _ in range(n):
        yield round(random.uniform(0, 1000000), 4)


def sorted_float_generator(n):
    for i in range(n):
        yield float(i)


def reverse_float_generator(n):
    for i in range(n, 0, -1):
        yield float(i)


def flat_float_generator(n):
    for _ in range(n):
        yield round(random.uniform(1.0, 5.0), 4)


def mixed_float_generator(n):
    half = n // 2
    for i in range(half):
        yield float(i)
    for _ in range(n - half):
        yield round(random.uniform(0, n), 4)


def almost_sorted_float_generator(n):
    arr = [float(i) for i in range(n)]

    swaps = max(1, int(n * 0.05))

    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]

    for v in arr:
        yield v


def generate_all(size):
    print("Generating FLOAT datasets for size:", size)

    for i in range(1, 4):
        save_stream(f"{OUTPUT_FOLDER}/random_{size}_{i}.txt",
                    random_float_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/sorted_{size}_{i}.txt",
                    sorted_float_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/reverse_{size}_{i}.txt",
                    reverse_float_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/flat_{size}_{i}.txt",
                    flat_float_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/mixed_{size}_{i}.txt",
                    mixed_float_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/almost_sorted_{size}_{i}.txt",
                    almost_sorted_float_generator(size))


for size in small_sizes + medium_sizes + large_sizes:
    generate_all(size)

print("All FLOAT datasets generated.")