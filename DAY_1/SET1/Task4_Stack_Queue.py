from collections import deque
from time import perf_counter

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        node = Node(value)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.top is None:
            return None
        value = self.top.value
        self.top = self.top.next
        return value

    def peek(self):
        return self.top.value if self.top else None


class Queue:
    def __init__(self):
        self.head = self.tail = None
        self.count = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self.count += 1

    def dequeue(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self.count -= 1
        return node.value

    def __len__(self):
        return self.count


def measure(add, remove, n):
    start = perf_counter()
    for i in range(n):
        add(i)
    for i in range(n):
        remove()
    return perf_counter() - start


def main():
    undo = Stack()
    amount = 168.94
    for new_amount in (180, 195.50, 210):
        undo.push(amount)
        amount = new_amount
        print("Edited:", amount)
    amount = undo.pop()
    print("Undo amount:", amount)
    dispatch = Queue()
    for order in ("O101", "O102", "O103"):
        dispatch.enqueue(order)
    print("Dispatched:", dispatch.dequeue(), dispatch.dequeue())
    print("Pending:", len(dispatch))

    builtin_stack = []
    for amount in (168.94, 180, 195.50):
        builtin_stack.append(amount)
    print("Built-in undo:", builtin_stack.pop())
    builtin_queue = deque(["O101", "O102", "O103"])
    print("Built-in dispatch:", builtin_queue.popleft(),
          builtin_queue.popleft())

    print("100,000 insertions and 100,000 removals each")
    stack, queue, standard, standard_q = Stack(), Queue(), [], deque()
    for name, add, remove in [
        ("Custom stack", stack.push, stack.pop),
        ("List stack", standard.append, standard.pop),
        ("Custom queue", queue.enqueue, queue.dequeue),
        ("Deque queue", standard_q.append, standard_q.popleft)
    ]:
        print(f"{name}: {measure(add, remove, 100000):.5f}s")
    print("Stack LIFO, queue FIFO; O(1) operations, O(n) storage.")


if __name__ == "__main__":
    main()
