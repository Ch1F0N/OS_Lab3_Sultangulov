import os
import mmap
import random
import time
import statistics

FILE_NAME = "mmap_test.bin"
FILE_SIZE = 100 * 1024 * 1024  # 100 MB
PAGE_SIZE = mmap.PAGESIZE     # обычно 4096
NUM_PAGES = 1000
RUNS = 5


def create_random_file():
    with open(FILE_NAME, "wb") as f:
        f.write(os.urandom(FILE_SIZE))


def measure_access(mm, page_indices):
    start = time.perf_counter()
    for page in page_indices:
        offset = page * PAGE_SIZE
        # чтение 1 байта достаточно, чтобы страница была затронута
        _ = mm[offset]
    end = time.perf_counter()
    return end - start


def run_experiment():
    with open(FILE_NAME, "rb") as f:
        mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)

        max_page = FILE_SIZE // PAGE_SIZE
        pages = random.sample(range(max_page), NUM_PAGES)
        random.shuffle(pages)

        t1 = measure_access(mm, pages)
        t2 = measure_access(mm, pages)

        mm.close()

    return t1, t2


def main():
    first_times = []
    second_times = []

    for i in range(RUNS):
        print(f"Запуск {i + 1}/{RUNS}")

        create_random_file()
        t1, t2 = run_experiment()
        os.remove(FILE_NAME)

        first_times.append(t1)
        second_times.append(t2)

        print(f"  Первый проход : {t1:.6f} сек")
        print(f"  Второй проход : {t2:.6f} сек\n")

    print("=== Средние значения ===")
    print(f"Первый проход : {statistics.mean(first_times):.6f} сек")
    print(f"Второй проход : {statistics.mean(second_times):.6f} сек")


if __name__ == "__main__":
    main()
