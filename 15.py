print("Ведущий, введите четырехзначное число с неповторяющимися цифрами:")
secret_number = input()
print("\n" * 25)
victory = False
print("Игрок, у вас 10 попыток, чтобы отгадать число!")
attempt = 1
while attempt <= 10:
    guess = input("Введите ваш вариант: ")
    bulls = 0
    cows = 0
    i = 0
    while i < 4:
        if guess[i] == secret_number[i]:
            bulls += 1
        i += 1
    i = 0
    while i < 4:
        j = 0
        while j < 4:
            if guess[i] == secret_number[j] and i != j:
                cows += 1
                break
            j += 1
        i += 1
    print(f"Быков: {bulls} Коров: {cows}")
    if bulls == 4:
        victory = True
        break
    attempt += 1
if victory:
    print("\nПобеда!")
else:
    print(f"\nПроигрыш! Загаданное число было: {secret_number}")