#Задание 1
def turtle(dat):
    if not isinstance(dat, list) or len(dat) == 0:
        return "Ошибка ввода"
    x = min(dat)
    return dat.index(x)

myn = [12]

print(turtle(myn))

#Задание 2
def anogramm(bambam, bimbam):
    coda1 = bambam.lower().replace(" ", "")
    coda2 = bimbam.lower().replace(" ", "")

    return sorted(coda1) == sorted(coda2)

b = "пОтОп"
a = "ТоПоТ"
print(anogramm(b, a))

#Задание 3. я скатал его с нейронки потому что даже когда сама нейронка же мне объяснила как его выполнять я не понял ничего

def sort_numbers(text):
    # 1. Разрезаем строку по пробелам в список строк: ['40', '5', '100', '12']
    str_list = text.split()
    
    # 2. Превращаем каждую строку в настоящее число (int): [40, 5, 100, 12]
    num_list = [int(x) for x in str_list]
    
    # 3. Сортируем числа по возрастанию: [5, 12, 40, 100]
    sorted_nums = sorted(num_list)
    
    # 4. Превращаем числа обратно в строки и склеиваем через пробел: "5 12 40 100"
    return " ".join(str(x) for x in sorted_nums)


print(sort_numbers("40 5 100 12"))
    