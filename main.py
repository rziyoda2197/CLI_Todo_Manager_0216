tasks = []


def show_tasks():
    if not tasks:
        print("Vazifalar yo'q.")
        return

    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "❌"
        print(f"{i}. {task['title']} [{status}]")


def add_task():
    title = input("Vazifa nomi: ")
    tasks.append({"title": title, "done": False})
    print("Qo'shildi!")


def complete_task():
    show_tasks()
    num = int(input("Qaysi vazifa bajarildi: "))
    tasks[num - 1]["done"] = True
    print("Bajarildi deb belgilandi.")


def delete_task():
    show_tasks()
    num = int(input("Qaysi vazifa o'chirilsin: "))
    tasks.pop(num - 1)
    print("O'chirildi.")


def main():
    while True:
        print("\n1. Ko'rish")
        print("2. Qo'shish")
        print("3. Bajarildi")
        print("4. O'chirish")
        print("0. Chiqish")

        choice = input("Tanla: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "0":
            break
        else:
            print("Xato tanlov")


if __name__ == "__main__":
    main()
