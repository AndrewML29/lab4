import random

def rand_int_array(n: int, low: int=0, high: int=1000, distinct: bool = False, seed: int | None = None) -> list[int]:
    """Генерирует список случайных целых чисел в диапазоне [low, high]."""
    rng = random.Random(seed)
    if distinct:
        return rng.sample(range(low,high + 1), n)
    return  [rng.randint(low,high) for _ in range(n)]

def reverse_sorted(n:int) -> list[int]:
    """Генерирует отсортированный по убыванию список целых чисел от n до 1."""
    return list(range(n,0,-1))

def sorted_array(n: int, seed: int | None = None) -> list[int]:
    """Генерирует отсортированный по возрастанию список целых чисел от 0 до n - 1."""
    return list(range(n))

def many_duplicates(n: int, k_unique: int = 5, seed: int | None = None) -> list[int]:
    """Генерирует список длины n с большим количеством повторяющихся значений."""
    rng = random.Random(seed)
    pool = list(range(k_unique))
    return [rng.choice(pool) for _ in range(n)]

def nearly_sorted(n: int, swaps: int = 5, seed: int | None = None) -> list[int]:
    """Генерирует почти отсортированный список, выполняя swaps случайных перестановок."""
    rng = random.Random(seed)
    arr = list(range(n))
    if n > 1:
        for _ in range(swaps):
            i = rng.randrange(n)
            j = rng.randrange(n)
            arr[i], arr[j] = arr[j], arr[i]
    return arr
