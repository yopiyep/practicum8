word = input()
answ = input()
print('\n' *25)
secret = ['*']*len(answ)
print(word, ''.join(secret), sep = '\n')
for _ in range(10):
    if input('Буква или слово (0 - буква, 1 - слово)?')=='0':
        ch = input()
        for i, c in enumerate(answ):
            if c == ch:
                secret[i] = ch
        print(''.join(secret))
        if ''.join(secret) == answ:
            print('Победа!')
            break
    elif input() == answ:
        print('Победа!')
    else:
        print('Проигрыш!')
        break
else:print('Проигрыш!')