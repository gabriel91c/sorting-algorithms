import random
import os
import string

OUTPUT_FOLDER = "datasets_char"

small_sizes = [20, 30, 50, 100]
medium_sizes = [1000, 10000, 50000]
large_sizes = [1000000]

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def save_stream(filename, generator):
    with open(filename, "w") as f:
        for value in generator:
            f.write(value + "\n")


def random_char_generator(n):
    for _ in range(n):
        yield random.choice(string.ascii_lowercase)


def sorted_char_generator(n):
    arr = [string.ascii_lowercase[i % 26] for i in range(n)]
    arr.sort()
    for ch in arr:
        yield ch


def reverse_char_generator(n):
    arr = [string.ascii_lowercase[i % 26] for i in range(n)]
    arr.sort(reverse=True)
    for ch in arr:
        yield ch


def flat_char_generator(n):
    letters = ['a', 'b', 'c', 'd', 'e']
    for _ in range(n):
        yield random.choice(letters)


def mixed_char_generator(n):
    half = n // 2

    for i in range(half):
        yield string.ascii_lowercase[i % 26]

    for _ in range(n - half):
        yield random.choice(string.ascii_lowercase)


def almost_sorted_char_generator(n):
    arr = [string.ascii_lowercase[i % 26] for i in range(n)]
    arr.sort()

    swaps = max(1, int(n * 0.05))

    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]

    for ch in arr:
        yield ch


def generate_all(size):
    print("Generating CHAR datasets for size:", size)

    for i in range(1, 4):
        save_stream(f"{OUTPUT_FOLDER}/random_{size}_{i}.txt",
                    random_char_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/sorted_{size}_{i}.txt",
                    sorted_char_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/reverse_{size}_{i}.txt",
                    reverse_char_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/flat_{size}_{i}.txt",
                    flat_char_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/mixed_{size}_{i}.txt",
                    mixed_char_generator(size))

        save_stream(f"{OUTPUT_FOLDER}/almost_sorted_{size}_{i}.txt",
                    almost_sorted_char_generator(size))


for size in small_sizes + medium_sizes + large_sizes:
    generate_all(size)

print("All CHAR datasets generated.")