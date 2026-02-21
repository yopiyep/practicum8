txt = input('')
srs = 1
max_srs = 1
for i in range(1, len(txt)):
    if txt[i] == txt[i - 1]:
        srs += 1
        max_srs = max(max_srs, srs)
    else:
        srs = 1
print(max_srs)