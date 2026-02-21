txt = input().split()
for i in txt:
    if i != i[0] and len(i) == len(set(i)):
        print(i)