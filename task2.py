from collections import deque

def is_palindrome(text):
    d = deque()

    for s in text:
        if s != " ":        # пропускаємо пробіли
            d.append(s.lower()) # додаємо символи в нижньому регістрі
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False

    return True



# перевірка:
if __name__ == "__main__":
    s = input("Введіть рядок: ")
    if is_palindrome(s):
        print("Це паліндром")
    else:
        print("Це не паліндром")