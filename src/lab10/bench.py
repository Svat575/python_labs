import csv
import timeit
from collections import deque
from pathlib import Path
from typing import Any

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import Node, ll_prepend

BENCH_HEADER = ["operation", "n", "list_sec", "fast_struct_sec", "speedup"]


def bench_queue(n: int) -> tuple[float, float]:
    """
    Measures execution time of n pop operations from the front of list vs deque.

    Input data
    ----------
    n: int
        Number of elements and pop operations.

    Returns
    -------
    Tuple of execution times in seconds: (list_time, deque_time).
        tuple[float, float]
    """
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)

    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """
    Measures execution time of n prepend operations on list vs singly linked list.

    Input data
    ----------
    n: int
        Number of elements to prepend.

    Returns
    -------
    Tuple of execution times in seconds: (list_time, linked_list_time).
        tuple[float, float]
    """
    lst: list[int] = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll() -> Node | None:
        head: Node | None = None
        for i in range(n):
            head = ll_prepend(head, i)
        return head

    t_ll = timeit.timeit(run_ll, number=1)

    return t_list, t_ll


def save_bench_csv(path: str | Path, rows: list[list[Any]]) -> None:
    """
    Saves benchmark results to a CSV file using write_csv from lab04 if available.

    Input data
    ----------
    path: str | Path
        Destination CSV file path.
    rows: list[list[Any]]
        Table rows excluding header.

    Returns
    -------
    None
    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if write_csv is not None:
        write_csv(rows, file_path, header=tuple(BENCH_HEADER))
        return

    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(BENCH_HEADER)
        writer.writerows(rows)


def run_benchmarks(sizes: tuple[int, ...] = (10_000, 100_000)) -> list[list[Any]]:
    """
    Runs queue and prepend benchmarks across given sizes and prints a formatted table.

    Input data
    ----------
    sizes: tuple[int, ...]
        Input sizes to benchmark.

    Returns
    -------
    Collected benchmark rows.
        list[list[Any]]
    """
    rows: list[list[Any]] = []

    print(f"{'Operation':<28} | {'n':>8} | {'list (с)':>10} | {'deque/ll (с)':>12} | {'Gain':>10}")
    print("-" * 80)

    for n in sizes:
        t_list_q, t_deque_q = bench_queue(n)
        ratio_q = t_list_q / t_deque_q if t_deque_q > 0 else 0.0
        rows.append(["queue_pop (list vs deque)", n, round(t_list_q, 6), round(t_deque_q, 6), f"{ratio_q:.1f}x"])
        print(f"{'queue_pop (list vs deque)':<28} | {n:>8} | {t_list_q:>10.6f} | {t_deque_q:>12.6f} | {ratio_q:>9.1f}x")

    for n in sizes:
        t_list_p, t_ll_p = bench_prepend(n)
        ratio_p = t_list_p / t_ll_p if t_ll_p > 0 else 0.0
        rows.append(["prepend (list vs ll)", n, round(t_list_p, 6), round(t_ll_p, 6), f"{ratio_p:.1f}x"])
        print(f"{'prepend (list vs ll)':<28} | {n:>8} | {t_list_p:>10.6f} | {t_ll_p:>12.6f} | {ratio_p:>9.1f}x")

    return rows


def main() -> None:
    """
    Entry point for running benchmarks and exporting results to data/lab10/bench.csv.

    Returns
    -------
    None
    """
    results = run_benchmarks()
    output_path = Path("data/lab10/bench.csv")
    save_bench_csv(output_path, results)
    print(f"\nResults has been saved in {output_path}")


if __name__ == "__main__":
    main()
