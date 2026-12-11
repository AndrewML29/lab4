def bubble_sort(arr: list[int]) -> list[int]:
    """Возвращает отсортированную копию списка (сортировка пузырьком)."""
    res = arr.copy()
    n = len(res)
    for i in range(n):
        for j in range(n - 1 - i):
            if res[j] > res[j+1]:
                res[j], res[j+1] = res[j+1], res[j]
    return res

def quick_sort(arr: list[int]) -> list[int]:
    """Возвращает отсортированную копию списка (быстрая сортировка)."""
    if len(arr) <= 1:
        return arr.copy()
    point = arr[len(arr)//2]
    lower = []
    middle = []
    higher = []
    for x in arr:
        if x < point:
            lower.append(x)
        elif x==point:
            middle.append(x)
        else:
            higher.append(x)
    return quick_sort(lower) + middle + quick_sort(higher)
