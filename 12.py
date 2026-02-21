import keyword

name = input()
sml = []
upp = []
for i in range(32):
        sml.append(chr(ord('а') + i))
        upp.append(chr(ord('А') + i))
chek = set(name) not in sml and set(name) not in upp and not keyword.iskeyword(name) and name.isidentifier()
print(chek)
print(sml)
print(upp)
print(set(name))