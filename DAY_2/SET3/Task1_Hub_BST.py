class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            self.size += 1
            return True
        current = self.root
        while True:
            if key == current.key:
                return False
            if key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(key)
                    break
                current = current.right
        self.size += 1
        return True

    def search(self, key):
        node, comparisons = self.root, 0
        while node:
            comparisons += 1
            if node.key == key:
                return True, comparisons
            node = node.left if key < node.key else node.right
        return False, comparisons

    def traverse(self, order):
        result = []

        def visit(node):
            if node is None:
                return
            if order == "preorder":
                result.append(node.key)
            visit(node.left)
            if order == "inorder":
                result.append(node.key)
            visit(node.right)
            if order == "postorder":
                result.append(node.key)

        visit(self.root)
        return result

    def height(self):
        if self.root is None:
            return 0
        pending = [(self.root, 1)]
        height = 0
        while pending:
            node, level = pending.pop()
            height = max(height, level)
            if node.left:
                pending.append((node.left, level + 1))
            if node.right:
                pending.append((node.right, level + 1))
        return height


def build_tree(values):
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


def main():
    hubs = ["MUM", "DEL", "PUN", "BLR", "KOL", "NAG", "AMD", "CHE",
            "JAI", "HYD", "LKO"]
    mixed = build_tree(hubs)
    ordered = build_tree(sorted(hubs))
    print("Mixed order:", hubs)
    print("Mixed tree height:", mixed.height(), "levels")
    print("Sorted order:", sorted(hubs))
    print("Sorted tree height:", ordered.height(), "levels")
    print("Minimum possible height:", len(hubs).bit_length())
    print("Search NAG:", mixed.search("NAG"), ordered.search("NAG"))
    print("Search PUN:", mixed.search("PUN"), ordered.search("PUN"))
    print("Missing:", mixed.search("XXX"))
    print("Sorted input creates a chain with O(n) search and insert.")
    print("Balanced BST search and insert take O(log n).")


if __name__ == "__main__":
    main()
