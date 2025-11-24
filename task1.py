from queue import Queue

queue = Queue()

def generate_request():
    # Створити нову заявку
    request = "Нова заявка"

    # Додати заявку до черги
    queue.put(request)
    print("Нова заявка створена і додана до черги")


def process_request():
    # Якщо черга не пуста:
    if not queue.empty():
        # Видалити заявку з черги
        request = queue.get()

        # Обробити заявку
        print("Обробка заявки...")
        print("Заявка оброблена")
    else:
        print("Черга пуста")


# Головний цикл програми:
while True:
    cmd = input("Натисніть Enter для створення та обробки заявки або 'q' для виходу: ")

    if cmd == 'q':
        print("Вихід з програми...")
        break  # користувач вийшов з програми

    # Якщо користувач не вийшов - створюємо й обробляємо заявку
    generate_request()
    process_request()
