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
    tokens = Queue()
    for i, patient in enumerate(["P000412", "P009871", "P015230", "P000077"], 1):
        tokens.enqueue((i, patient))
        print("Token issued:", i, patient)
    print("Serving:", tokens.dequeue())
    print("Serving:", tokens.dequeue())
    print("Waiting:", len(tokens))

    history = Stack()
    for patient in ["P000412", "P009871", "P000077", "P015230"]:
        history.push(patient)
        print("Opened:", patient)
    print("Back from:", history.pop())
    print("Now viewing:", history.peek())
    print("Queue FIFO and stack LIFO: O(1) operations, O(n) space.")


if __name__ == "__main__":
    main()
