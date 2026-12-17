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


def main():
    review = Queue()
    for txn in ("T500121", "T504501", "T531001", "T577001"):
        review.enqueue(txn)
    print("First review:", review.dequeue())
    print("Second review:", review.dequeue())
    print("Pending:", len(review))
    adjustments = Stack()
    for entry in ("Credit 500", "Debit 150", "Credit 250"):
        adjustments.push(entry)
    print("Reversed:", adjustments.pop())
    print("Latest remaining:", adjustments.peek())
    print("FIFO and LIFO operations: O(1), space O(n).")


if __name__ == "__main__":
    main()
