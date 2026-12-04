#Задание 1

def bambam():
    print("""“Don't compare yourself with anyone in this world…
if you do so, you are insulting yourself.”
                                        Bill Gates""")
bambam()

#Задание 2

def bimbam(a, b):
    tor = 0

    if a > b:
        tor += b
        for i in range(b, a):
            tor += 1
            if tor % 2 == 0:
                print(tor)
    elif a == b:
        if a % 2 == 0:
            print(a)
        else:
            print(0)
    else:
        tor += a
        for i in range(a, b):
            tor += 1
            if tor % 2 == 0:
                print(tor)

#Задание 3

#Задание 4

def bambim(a, b, c, d, e):
    list1 = [a, b, c, d, e]
    return min(list1)

#Задание 5

def bimbim(a, b):
    tor = 0
    if a > b:
        tor += b
        for i in range(b, a):
            tor *= i
    elif a == b:
        tor = a * b
    else:
        tor += a
        for i in range(a, b):
            tor *= i
    return tor

#Задание 6

def bumbam(a):
    print(len(str(a)))

#Задание 7

def bumbambim(a):
    a = str(a)

    b = a[::-1]
    if a == b:
        print("true")
    else:
        print("false")



