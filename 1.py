text = input()
amont = text.count(' ')
spaces = 0
for i  in range(amont):
    spaces = text.count(' ' * amont)
    if spaces == 0:
        amont -= 1
    elif spaces == 1:
        break
print(amont)