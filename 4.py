txt = list(input(''))
txt.sort(reverse = False)
hd_lttr = 1
for i in range(1, len(txt)):
    if txt[i] == txt[i - 1]:
        hd_lttr += 1
    else:
        if hd_lttr == 3:
            break
        else:
            hd_lttr = 1
print(txt[i-1])