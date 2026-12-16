import os
from pathlib import Path
from rich.console import Console
from structures import MyHashTable, BSTree

os.system("")
console = Console(force_terminal=True, legacy_windows=False)


def test_hashtable():
    console.print("[yellow]Початок тестування MyHashTable...[/yellow]")
    table = MyHashTable(capacity=7)
    console.print("[green]Екземпляр MyHashTable успішно створено[/green]")

    console.print("[yellow]Тестування методів put та get...[/yellow]")
    table.put("apple", 10)
    table.put("banana", 20)
    table.put("cherry", 30)
    console.print(f"[green]apple = {table.get('apple')}, len = {len(table)}[/green]")

    console.print("[yellow]Тестування оновлення значення...[/yellow]")
    table.put("apple", 100)
    console.print(f"[green]apple після оновлення = {table.get('apple')}[/green]")

    console.print("[yellow]Тестування пошуку відсутнього ключа...[/yellow]")
    try:
        table.get("orange")
    except KeyError as e:
        console.print(f"[red]Помилка: ключ {e} не знайдено у MyHashTable[/red]")

    console.print("[yellow]Тестування перехешування...[/yellow]")
    table.put("date", 40)
    table.put("elderberry", 50)
    table.put("fig", 60)
    console.print(f"[green]Перехешування виконано, capacity = {table.capacity}, len = {len(table)}[/green]")
    return table


def test_bstree():
    console.print("\n[yellow]Початок тестування BSTree...[/yellow]")
    tree = BSTree()
    console.print("[green]Екземпляр BSTree успішно створено[/green]")

    console.print("[yellow]Тестування методів insert та search...[/yellow]")
    tree.insert(50, "Корінь")
    tree.insert(20, "Лівий")
    tree.insert(80, "Правий")
    console.print(f"[green]Знайдено ключ 20: {tree.search(20)}[/green]")
    console.print(f"[green]Знайдено ключ 80: {tree.search(80)}[/green]")

    console.print("[yellow]Тестування пошуку відсутнього ключа...[/yellow]")
    try:
        tree.search(99)
    except KeyError as e:
        console.print(f"[red]Помилка: ключ {e} не знайдено у BSTree[/red]")


def test_persistence(table):
    console.print("\n[yellow]Початок тестування збереження у JSON...[/yellow]")
    json_file = Path("hashtable_data.json")
    table.save_to_json(json_file)
    console.print(f"[green]Дані збережено у {json_file}[/green]")

    console.print("[yellow]Завантаження даних у нову хеш-таблицю...[/yellow]")
    restored = MyHashTable(capacity=7)
    if restored.load_from_json(json_file):
        console.print(
            f"[green]Таблицю відновлено, len = {len(restored)}, "
            f"apple = {restored.get('apple')}, fig = {restored.get('fig')}[/green]"
        )

    console.print("[yellow]Тестування завантаження відсутнього файлу...[/yellow]")
    if not restored.load_from_json("missing_file.json"):
        console.print("[red]Не вдалося завантажити missing_file.json[/red]")

    console.print("[yellow]Тестування завантаження пошкодженого JSON...[/yellow]")
    broken_file = Path("broken_data.json")
    with open(broken_file, "w", encoding="utf-8") as f:
        f.write("{пошкоджений json")

    if not restored.load_from_json(broken_file):
        console.print("[red]Не вдалося завантажити broken_data.json[/red]")
    broken_file.unlink()


def main():
    console.print("[green]Модулі пакета structures успішно імпортовано[/green]\n")
    table = test_hashtable()
    test_bstree()
    test_persistence(table)


main()
