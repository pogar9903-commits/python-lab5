import json
from datetime import datetime
from pathlib import Path


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def next_prime(n):
    num = n
    while not is_prime(num):
        num += 1
    return num


class MyHashTable:
    def __init__(self, capacity=11, c=1):
        self.capacity = capacity
        self.size = 0
        self._c = c
        self._table = [None] * capacity

    def _log_insert(self, key):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("history.log", "a", encoding="utf-8") as f:
            f.write(f"[{now}] Додано елемент: Ключ={key}\n")

    def _index(self, i, key):
        return (hash(key) + i * self._c) % self.capacity

    def _rehash(self):
        old_table = self._table
        self.capacity = next_prime(self.capacity * 2)
        self._table = [None] * self.capacity
        self.size = 0

        for item in old_table:
            if item is not None:
                self.put(item[0], item[1], log=False)

    def put(self, key, value, log=True):
        for i in range(self.capacity):
            idx = self._index(i, key)
            cell = self._table[idx]

            if cell is None:
                self._table[idx] = (key, value)
                self.size += 1
                if log:
                    self._log_insert(key)
                if self.size / self.capacity > 0.7:
                    self._rehash()
                return

            if cell[0] == key:
                self._table[idx] = (key, value)
                if log:
                    self._log_insert(key)
                return

    def get(self, key):
        for i in range(self.capacity):
            idx = self._index(i, key)
            cell = self._table[idx]

            if cell is None:
                raise KeyError(key)

            if cell[0] == key:
                return cell[1]

        raise KeyError(key)

    def save_to_json(self, file_path):
        path = Path(file_path)
        data = []
        for item in self._table:
            if item is not None:
                data.append({"key": item[0], "value": item[1]})

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_from_json(self, file_path):
        path = Path(file_path)
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"Помилка: файл '{path}' не знайдено")
            return False
        except json.JSONDecodeError:
            print(f"Помилка: файл '{path}' пошкоджений")
            return False

        self._table = [None] * self.capacity
        self.size = 0
        for item in data:
            self.put(item["key"], item["value"], log=False)
        return True

    def __len__(self):
        return self.size
