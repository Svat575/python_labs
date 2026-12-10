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

    for val in reversed(values):
        head = Node(val, next=head)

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
