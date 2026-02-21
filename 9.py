txt = input().split()
txt.sort(reverse = False)
for i in range(1, len(txt)):
    if txt[i] == txt[i-1]:
        print(txt[i])