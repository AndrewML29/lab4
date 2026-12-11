import time
from typing import Callable  # noqa: UP035

from algo_pkg.generators import (
    many_duplicates,
    nearly_sorted,
    rand_int_array,
    reverse_sorted,
    sorted_array,
)
from algo_pkg.sorting import bubble_sort, quick_sort


def timeit_once(func: Callable, *args, **kwargs) -> float:
    """Измеряет время одного запуска функции func с переданными аргументами в секундах."""
    start = time.perf_counter()
    func(*args, **kwargs)
    return time.perf_counter() - start


def benchmark_sorts(arrays: dict[str, list], algos: dict[str, Callable], repeats: int=5) -> dict[str, dict[str, float]]:
    """Замеряет среднее время работы алгоритмов сортировки на наборе тестовых массивов."""
    results: dict[str, dict[str, float]] = {}
    for arr_name, arr in arrays.items():
        results[arr_name] = {}
        for algo_name, algo_func in algos.items():
            total = 0.0
            for _ in range(repeats):
                total += timeit_once(algo_func, arr.copy())
            results[arr_name][algo_name] = total / repeats
    return results


if __name__ == "__main__":
    sizes = [100, 1000, 10000]
    test_arrays: dict[str, list] = {}

    for size in sizes:
        test_arrays[f"random_{size}"] = rand_int_array(size, seed=42)
        test_arrays[f"sorted_{size}"] = sorted_array(size)
        test_arrays[f"reverse_{size}"] = reverse_sorted(size)
        test_arrays[f"nearly_sorted_{size}"] = nearly_sorted(size, swaps=10, seed=42)
        test_arrays[f"duplicates_{size}"] = many_duplicates(size, k_unique=5, seed=42)

    algorithms = {
        "bubble_sort": bubble_sort,
        "quick_sort": quick_sort,
    }

    report = benchmark_sorts(test_arrays, algorithms, repeats=5)

    print("| Набор данных | bubble_sort (сек) | quick_sort (сек) |")
    for dataset, timings in report.items():
        print(
            f"| {dataset} | {timings['bubble_sort']:.6f} | {timings['quick_sort']:.6f} |"
        )
