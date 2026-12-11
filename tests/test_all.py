import pytest

from algo_pkg.benchmark import benchmark_sorts, timeit_once
from algo_pkg.generators import (
    many_duplicates,
    nearly_sorted,
    sorted_array,
    rand_int_array,
    reverse_sorted,
)
from algo_pkg.recurrence import fib_iterative, fib_recursive
from algo_pkg.sorting import bubble_sort, quick_sort
from algo_pkg.structures import EmptyQueueError, Queue


def test_fibonacci():
    assert fib_iterative(0) == 0
    assert fib_iterative(1) == 1
    assert fib_iterative(7) == 13
    assert fib_recursive(0) == 0
    assert fib_recursive(7) == 13

    with pytest.raises(ValueError):
        fib_recursive(-1)
    with pytest.raises(TypeError):
        fib_recursive(3.5)
    with pytest.raises(TypeError):
        fib_recursive(True)


def test_sorting():
    cases = [
        [],
        reverse_sorted(20),
        nearly_sorted(20, swaps=3, seed=42),
        many_duplicates(20, k_unique=4, seed=42),
        rand_int_array(30, seed=42),
        sorted_array(20),
    ]

    for arr in cases:
        original = arr.copy()
        expected = sorted(arr)
        assert bubble_sort(arr) == expected
        assert quick_sort(arr) == expected
        assert arr == original


def test_queue():
    q = Queue()
    assert q.isempty() is True
    assert len(q) == 0

    with pytest.raises(EmptyQueueError):
        q.dequeue()
    with pytest.raises(EmptyQueueError):
        q.first()

    q.enqueue(10)
    assert bool(q) is True
    q.enqueue(20)
    assert q.isempty() is False
    assert len(q) == 2
    assert q.first() == 10
    assert q.dequeue() == 10
    assert len(q) == 1
    assert q.dequeue() == 20
    assert q.isempty() is True
    assert bool(q) is False


def test_generators_and_benchmark():
    assert rand_int_array(10, seed=123) == rand_int_array(10, seed=123)
    distinct_arr = rand_int_array(10, low=1, high=20, distinct=True, seed=1)
    assert len(distinct_arr) == len(set(distinct_arr))

    res = benchmark_sorts({"small": [3, 1, 2]}, {"bubble": bubble_sort, "quick": quick_sort})
    assert "small" in res
    assert res["small"]["bubble"] >= 0
    assert timeit_once(sum, [1, 2, 3]) >= 0
