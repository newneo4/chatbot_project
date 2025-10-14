import os
from datetime import date

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIRTHDAYS_FILE = os.path.join(base_dir, "data", "birthdays.txt")

def load_birthdays(filename=BIRTHDAYS_FILE):
    birthdays = []
    try:
        with open(filename, "r") as f:
            for line in f:
                birthdays.append(line.strip())
    except FileNotFoundError:
        print(f"Archivo no encontrado: {filename}")
    return birthdays

def days_until_birthday(birthday_str):
    today = date.today()
    day, month = map(int, birthday_str.split("-"))
    next_birthday = date(today.year, month, day)

    if next_birthday < today:
        next_birthday = date(today.year + 1, month, day)

    delta = next_birthday - today
    return delta.days

def add_birthday(birthday_str):
    birthdays = load_birthdays()
    if birthday_str not in birthdays:
        with open(BIRTHDAYS_FILE, "a") as f:
            f.write(birthday_str + "\n")
        birthdays.append(birthday_str)
    return birthdays

def check_birthday(newWord):
    try:
        day, month = map(int, newWord.split("-"))
        assert 1 <= day <= 31 and 1 <= month <= 12
    except Exception:
        return False

    today_str = date.today().strftime("%d-%m")

    birthdays_list = add_birthday(newWord)

    if newWord == today_str:
        print("Hoy es un cumpleaños")
        return True

    days_left = days_until_birthday(newWord)
    if days_left == 0:
        print("Hoy es un cumpleaños")
    else:
        print(f"Faltan {days_left} día(s) para el {newWord}.")
    return True
