txt = list(input(''))
txt.sort(reverse = False)
count = 1
for i in range(1, len(txt)):
    if txt[i] != txt[i - 1]:
        count += 1
print(count)