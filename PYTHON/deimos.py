#Задание 1

def bambam():
    print("""“Don't let the noise of others' opinions
drown out your own inner voice.”
                                    Steve Jobs""")
bambam()

#Задание 2

def bimbam(a, b):
    if a > b:
        for i in range(b + 1, a):
            if i % 2 != 0:
                print(i)
    else:
        for i in range(a + 1, b):
            if i % 2 != 0:
                print(i)

#Задание 3

def bambum(a, b, c):
    if b == "h":
        print(c * a)
    elif b == "v":
        for i in range(a):
            print(c)

#Задание 4

def bambim(a, b, c, d):
    list1 = [a, b, c, d]
    return max(list1)

#Задание 5

def bimbim(a, b):
    tor = 0
    if a > b:
        for i in range(b, a + 1):
            tor += i
    else:
        for i in range(a, b + 1):
            tor += i
    return tor

#Задание 6

def bumbam(a):
    if a < 2:
        return False
    for i in range(2, a):
        if a % i == 0:
            return False
    return True

#Задание 7

def bumbambim(a):
    a = str(a)
    if len(a) != 6:
        return False
    if int(a[0]) + int(a[1]) + int(a[2]) == int(a[3]) + int(a[4]) + int(a[5]):
        return True
    else:
        return False