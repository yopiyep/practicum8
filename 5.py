txt1 = input()
txt2 = input()
txt3 = input()
sum = set(txt1 + txt2 + txt3)
for i in sum:
    if (i in txt1)+(i in txt2)+(i in txt3)==1:
        print(i)