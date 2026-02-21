text = input()

count = 0
for i in text:
    if i == '(':
        count += 1
    elif i == ')':
        count -= 1
    if count < 0:
        break

print(count == 0)