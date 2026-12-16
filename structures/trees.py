from datetime import datetime


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BSTree:
    def __init__(self):
        self._root = None

    def _log_insert(self, key):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("history.log", "a", encoding="utf-8") as f:
            f.write(f"[{now}] Додано елемент: Ключ={key}\n")

    def insert(self, key, value):
        self._root = self._insert(self._root, key, value)
        self._log_insert(key)

    def _insert(self, node, key, value):
        if node is None:
            return Node(key, value)
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
        return node

    def search(self, key):
        return self._search(self._root, key)

    def _search(self, node, key):
        if node is None:
            raise KeyError(key)
        if key < node.key:
            return self._search(node.left, key)
        if key > node.key:
            return self._search(node.right, key)
        return node.value
