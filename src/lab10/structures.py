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

if __name__ == "__main__":
    print("Check: '\\textbf{(9 + 13) / 4}'", "[" + str(is_balanced("\\textbf{(9 + 13) / 4}")) + "]")
    print("Check: '\\textit{(9 * 0.5)) / 4}'", "[" + str(is_balanced("\\textit{(9 * 0.5)) / 4}")) + "]")
