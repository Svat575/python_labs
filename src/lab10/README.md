# Лабораторная работа №10

## Реализация модулей

### Модуль стека и очереди
```py
from collections import deque
from typing import Any


def stack_push(st: list[Any], item: Any) -> None:
    """
    Pushes an element onto the top of the stack.

    Input data
    ----------
    st: list[Any]
        Stack represented as a standard Python list.
    item: Any
        Element to add to the stack.

    Returns
    -------
    None
    """
    st.append(item)


def stack_pop(st: list[Any]) -> Any:
    """
    Removes and returns the top element of the stack.

    Input data
    ----------
    st: list[Any]
        Stack represented as a standard Python list.

    Returns
    -------
    Top element of the stack.
        Any

    Raises
    ------
    IndexError: Stack is empty.
    """
    if stack_is_empty(st):
        raise IndexError("Cannot pop from an empty stack.")
    return st.pop()


def stack_peek(st: list[Any]) -> Any | None:
    """
    Returns the top element of the stack without removing it.

    Input data
    ----------
    st: list[Any]
        Stack represented as a standard Python list.

    Returns
    -------
    Top element of the stack or None if the stack is empty.
        Any | None
    """
    if stack_is_empty(st):
        return None
    return st[-1]


def stack_is_empty(st: list[Any]) -> bool:
    """
    Checks whether the stack is empty.

    Input data
    ----------
    st: list[Any]
        Stack represented as a standard Python list.

    Returns
    -------
    True if the stack has no elements, False otherwise.
        bool
    """
    return len(st) == 0


def queue_enqueue(q: deque[Any], item: Any) -> None:
    """
    Adds an element to the back of the queue.

    Input data
    ----------
    q: deque[Any]
        Queue represented as collections.deque.
    item: Any
        Element to enqueue.

    Returns
    -------
    None
    """
    q.append(item)


def queue_dequeue(q: deque[Any]) -> Any:
    """
    Removes and returns the front element of the queue.

    Input data
    ----------
    q: deque[Any]
        Queue represented as collections.deque.

    Returns
    -------
    Front element of the queue.
        Any

    Raises
    ------
    IndexError: Queue is empty.
    """
    if queue_is_empty(q):
        raise IndexError("Cannot dequeue from an empty queue.")
    return q.popleft()


def queue_peek(q: deque[Any]) -> Any | None:
    """
    Returns the front element of the queue without removing it.

    Input data
    ----------
    q: deque[Any]
        Queue represented as collections.deque.

    Returns
    -------
    Front element of the queue or None if the queue is empty.
        Any | None
    """
    if queue_is_empty(q):
        return None
    return q[0]


def queue_is_empty(q: deque[Any]) -> bool:
    """
    Checks whether the queue is empty.

    Input data
    ----------
    q: deque[Any]
        Queue represented as collections.deque.

    Returns
    -------
    True if the queue has no elements, False otherwise.
        bool
    """
    return len(q) == 0


def is_balanced(s: str) -> bool:
    """
    Validates bracket sequence balance for (), [], and {} using a stack.
    Non-bracket characters are ignored.

    Input data
    ----------
    s: str
        Input string containing brackets and arbitrary characters.

    Returns
    -------
    True if brackets are properly balanced, False otherwise.
        bool
    """
    st: list[str] = []
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())

    for ch in s:
        if ch in opening:
            stack_push(st, ch)
        elif ch in pairs and (stack_is_empty(st) or stack_pop(st) != pairs[ch]):
            return False

    return stack_is_empty(st)
```

### Модуль односвязного списка
```py
class Node:
    def __init__(self, value, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


def ll_from_list(values) -> Node | None:
    """
    Builds a singly linked list from an iterable of values.

    Input data
    ----------
    values:
        Sequence of elements to populate the list.

    Returns
    -------
    Head node of the created linked list, or None if values is empty.
        Node | None
    """
    head: Node | None = None
    tail: Node | None = None

    for val in values:
        new_node = Node(val)
        if head is None:
            head = new_node
            tail = new_node
        else:
            assert tail is not None
            tail.next = new_node
            tail = new_node

    return head


def ll_to_list(head: Node | None) -> list:
    """
    Converts a singly linked list into a standard Python list.

    Input data
    ----------
    head: Node | None
        Head node of the linked list.

    Returns
    -------
    List of node values from head to tail.
        list
    """
    result: list = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    """
    Counts the number of nodes in the linked list.

    Input data
    ----------
    head: Node | None
        Head node of the linked list.

    Returns
    -------
    Total number of nodes.
        int
    """
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head: Node | None, value) -> Node:
    """
    Inserts a new node at the beginning of the linked list in O(1) time.

    Input data
    ----------
    head: Node | None
        Current head of the linked list.
    value:
        Value to insert.

    Returns
    -------
    New head node of the linked list.
        Node
    """
    return Node(value, next=head)


def ll_append(head: Node | None, value) -> Node:
    """
    Appends a new node to the end of the linked list in O(n) time.

    Input data
    ----------
    head: Node | None
        Current head of the linked list.
    value:
        Value to append.

    Returns
    -------
    Head node of the linked list.
        Node
    """
    new_node = Node(value)
    if head is None:
        return new_node

    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """
    Inserts a new node at the specified index in the linked list.

    Input data
    ----------
    head: Node | None
        Current head of the linked list.
    idx: int
        Target insertion index in range [0, length].
    value:
        Value to insert.

    Returns
    -------
    Head node of the updated linked list.
        Node

    Raises
    ------
    IndexError: Insertion index out of range.
    """
    if idx < 0:
        raise IndexError(f"Index out of range: {idx}")

    if idx == 0:
        return ll_prepend(head, value)

    cur = head
    pos = 0
    while cur is not None and pos < idx - 1:
        cur = cur.next
        pos += 1

    if cur is None:
        raise IndexError(f"Index out of range: {idx}")

    cur.next = Node(value, next=cur.next)
    return head  # type: ignore[return-value]


def ll_remove(head: Node | None, value) -> Node | None:
    """
    Removes the first node matching the given value.

    Input data
    ----------
    head: Node | None
        Current head of the linked list.
    value:
        Value to remove.

    Returns
    -------
    Head node of the updated linked list.
        Node | None

    Raises
    ------
    ValueError: Value not found in linked list.
    """
    if head is None:
        raise ValueError(f"Value {value!r} not found in linked list.")

    if head.value == value:
        return head.next

    prev = head
    cur = head.next
    while cur is not None:
        if cur.value == value:
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next

    raise ValueError(f"Value {value!r} not found in linked list.")


def ll_reverse(head: Node | None) -> Node | None:
    """
    Reverses the linked list in-place using three pointers.

    Input data
    ----------
    head: Node | None
        Current head of the linked list.

    Returns
    -------
    New head node of the reversed linked list.
        Node | None
    """
    prev: Node | None = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head: Node | None) -> str:
    """
    Returns a string representation of the linked list.

    Input data
    ----------
    head: Node | None
        Head node of the linked list.

    Returns
    -------
    Formatted chain string (e.g. '[1] -> [2] -> None').
        str
    """
    parts: list[str] = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value!r}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)
```

### Модуль бенчмарков (`src/lab10/bench.py`)
```py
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
```

## Сценарий проверок

### 1. Проверка скобочных последовательностей
В конец `structures.py` добавляем:
```py
if __name__ == "__main__":
    print("Check: '\\textbf{(9 + 13) / 4}'", "[" + str(is_balanced("\\textbf{(9 + 13) / 4}")) + "]")
    print("Check: '\\textit{(9 * 0.5)) / 4}'", "[" + str(is_balanced("\\textit{(9 * 0.5)) / 4}")) + "]")
```

```bash
python -m src.lab10.structures
```

| ![Скриншот №1](../../images/lab10/ex01.png "Проверка скобок") |
| :--: |
| Рис 1. Проверка скобок |

### 2. Операции над односвязным списком и разворот

```py
if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("Source list:", ll_repr(head))
    print("Len:", ll_length(head))

    head = ll_prepend(head, 0)
    print("After ll_prepend(0):", ll_repr(head))

    head = ll_append(head, 4)
    print("After ll_append(4):", ll_repr(head))

    head = ll_insert(head, 2, 99)
    print("After ll_insert(2, 99):", ll_repr(head))

    head = ll_remove(head, 99)
    print("After ll_remove(99):", ll_repr(head))

    print("\nДо ll_reverse:", ll_repr(head))
    head = ll_reverse(head)
    print("After ll_reverse:", ll_repr(head))
    print("In usual list:", ll_to_list(head))
```

| ![Скриншот №2](../../images/lab10/ex02.png "Односвязный список до и после ll_reverse") |
| :--: |
| Рис 2. Односвязный список до и после `ll_reverse` |

### 3. Запуск бенчмарков производительности
```bash
python -m src.lab10.bench
```

| ![Скриншот №3](../../images/lab10/ex03.png "Таблица результатов бенчмарка") |
| :--: |
| Рис 3. Таблица результатов бенчмарка |

## Итоговый файл результатов

```csv
operation,n,list_sec,fast_struct_sec,speedup
queue_pop (list vs deque),10000,0.003737,0.000375,10.0x
queue_pop (list vs deque),100000,0.367637,0.00405,90.8x
prepend (list vs ll),10000,0.00746,0.002381,3.1x
prepend (list vs ll),100000,0.714378,0.024538,29.1x
```
