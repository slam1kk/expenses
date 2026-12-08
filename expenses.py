import json
import os
import datetime

DATA_FILE = os.environ.get("DATA_FILE", "data/expenses.json")


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save(items):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


def show_menu():
    print("""
=== Трекер расходов ===
1 - показать все расходы
2 - добавить расход
3 - итоги по категориям
4 - удалить расход
0 - выход""")


def list_items(items):
    if not items:
        print("Расходов пока нет.")
        return
    for i, it in enumerate(items, 1):
        print(f"{i}. {it['date']}  {it['category']:<12} {it['amount']:>9.2f} руб.  {it['note']}")


def add_item(items):
    category = input("Категория (еда, транспорт, ...): ").strip() or "прочее"
    while True:
        raw = input("Сумма: ").strip().replace(",", ".")
        try:
            amount = float(raw)
            if amount > 0:
                break
        except ValueError:
            pass
        print("Введите положительное число!")
    note = input("Комментарий (можно пропустить): ").strip()
    items.append({
        "date": datetime.date.today().isoformat(),
        "category": category,
        "amount": amount,
        "note": note,
    })
    save(items)
    print("Добавлено.")


def totals(items):
    if not items:
        print("Расходов пока нет.")
        return
    by_cat = {}
    for it in items:
        by_cat[it["category"]] = by_cat.get(it["category"], 0) + it["amount"]
    for cat, s in sorted(by_cat.items(), key=lambda x: -x[1]):
        print(f"{cat:<12} {s:>9.2f} руб.")
    print(f"{'ИТОГО':<12} {sum(by_cat.values()):>9.2f} руб.")


def delete_item(items):
    list_items(items)
    if not items:
        return
    raw = input("Номер расхода для удаления: ").strip()
    if raw.isdigit() and 1 <= int(raw) <= len(items):
        items.pop(int(raw) - 1)
        save(items)
        print("Удалено.")
    else:
        print("Неверный номер.")


def main():
    items = load()
    while True:
        show_menu()
        choice = input("> ").strip()
        if choice == "1":
            list_items(items)
        elif choice == "2":
            add_item(items)
        elif choice == "3":
            totals(items)
        elif choice == "4":
            delete_item(items)
        elif choice == "0":
            print("До свидания!")
            break


if __name__ == "__main__":
    main()