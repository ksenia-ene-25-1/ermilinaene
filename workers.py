def get_worker(reference_year):
    first = input("Фамилия и инициалы: ").strip()
    second = input("Должность: ").strip()
    try:
        year = int(input("Год приёма: "))
        if not first or not second or not 1 <= year <= reference_year:
            raise ValueError
    except ValueError:
        print("Ошибка в полях записи")
        return None
    return {"name": first, "post": second, "year": year}


def sort_workers(records):
    return sorted(records, key=lambda row: row["name"].casefold())


def select_workers(records, period, reference_year):
    return [row for row in records if reference_year - row["year"] > period]


def display_workers(records):
    if not records:
        print("Список пуст")
    for number, row in enumerate(records, 1):
        print(f"{number}. ФИО: {row['name']} | Должность: {row['post']} | Год: {row['year']}")


def display_help():
    print("add — добавить, list — список, select СТАЖ — отбор, help — справка, exit — выход")


def main():
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка в отчётном годе")
        return 1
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
            try:
                period = int(parts[1])
                if period < 0:
                    raise ValueError
            except ValueError:
                print("Стаж должен быть неотрицательным целым числом")
                continue
            found = select_workers(records, period, reference_year)
            if found:
                display_workers(found)
            else:
                print("Совпадений нет")
        elif len(parts) != 1:
            print("Лишний аргумент")
        elif command == "exit":
            return
        elif command == "help":
            display_help()
        elif command == "list":
            display_workers(records)
        elif command == "add":
            row = get_worker(reference_year)
            if row is not None:
                records.append(row)
                records = sort_workers(records)
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    raise SystemExit(main())
