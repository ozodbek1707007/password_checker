import os

password = input("Введите пароль: ")
digits = 0
uppers = 0
common = []

folder = os.path.dirname(__file__)
path = os.path.join(folder, "common.txt")
file = open(path)
for line in file:
    common.append(line.strip())
file.close()

for symbol in password:
    if symbol in "0123456789":
        digits = digits  + 1
for symbol in password:
    if symbol in "QWERTYUIOPASDFGHJKLZXCVBNM":
        uppers = uppers + 1

problems = 0
for word in common:
    if word in password.lower():
        print("Часто используемые пароли!")
        problems = problems + 1
if len (password) < 8:
    print("Слишком короткий пароль!")
    problems = problems + 1
if digits == 0:
    print("Нет ни одной цифры!")
    problems = problems + 1
if uppers == 0:
    print("Нет ни одной заглавной буквы!")
    problems = problems + 1
if problems == 0:
    print("Надежный пароль!")
