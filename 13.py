count = 0
while True:
    count += 1
    tckt = input()
    left = tckt[:len(tckt) // 2]
    right = tckt[len(tckt) // 2:]
    if len(tckt) % 2 == 0 and sum(map(int, left)) == sum(map(int, right)):
        print(count)



