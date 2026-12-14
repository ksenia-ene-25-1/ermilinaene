def read_record():
    first = input("Название: ").strip()
    second = input("Автор: ").strip()
    try:
        year = int(input("Год издания: "))
        if not first or not second or not 1 <= year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка в полях записи")
        return None
    return {"title": first, "author": second, "published": year}


def sort_records(records):
    return sorted(records, key=lambda row: row["author"].casefold())


def select_records(records, title):
    return [row for row in records if row["title"].casefold() == title.strip().casefold()]


def display_records(records):
    if not records:
        print("Список пуст")
    for number, row in enumerate(records, 1):
        print(f"{number}. Название: {row['title']} | Автор: {row['author']} | Год: {row['published']}")


def display_help():
    print("add — добавить, list — список, select НАЗВАНИЕ — отбор, help — справка, exit — выход")


def check_records():
    from copy import deepcopy

    first = {"title": "Белый снег", "author": "Яковлев А.", "published": 2001}
    second = {"title": "Белый снег", "author": "Антонов И.", "published": 2005}
    third = {"title": "Море", "author": "Антонов И.", "published": 2020}
    records = [first, second, third]
    original = deepcopy(records)
    assert sort_records(records) == [second, third, first]
    assert select_records(records, "БЕЛЫЙ СНЕГ") == [first, second]
    assert select_records(records, "снег") == []
    assert select_records([], "Море") == []
    assert select_records(records, " Море ") == [third]
    assert records == original
    print("Сортировка, поиск и сохранность записей проверены")


def main():
    import sys

    if sys.argv[1:] == ["--test"]:
        check_records()
        return
    records = []
    display_help()
    while True:
        try:
            parts = input("Команда: ").strip().split(maxsplit=1)
        except EOFError:
            return
        if not parts:
            continue
        command = parts[0].casefold()
        if command == "select":
            if len(parts) != 2:
                print("Укажите аргумент select")
                continue
            found = select_records(records, parts[1])
            if found:
                display_records(found)
            else:
                print("Совпадений нет")
        elif len(parts) != 1:
            print("Лишний аргумент")
        elif command == "exit":
            return
        elif command == "help":
            display_help()
        elif command == "list":
            display_records(records)
        elif command == "add":
            row = read_record()
            if row is not None:
                records.append(row)
                records = sort_records(records)
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    raise SystemExit(main())
