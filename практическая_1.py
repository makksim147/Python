OK = 0
zap_num = [0]
while OK == 0:
    print('Для выхода напишите stop или exit в 3 строке')
    number_1 = int(input('Введите число 1: '))
    number_2 = int(input('Введите число 2: '))
    calculate = str(input('Введите действие(+, -, *, /, //, %, **, сравнить, побитовые операторы): '))
    if calculate == '+' :
        print(number_1 + number_2)
    elif calculate == '-':
        print(number_1 - number_2)
    elif calculate == '*':
        print(number_1 * number_2)
    elif calculate == '/':
        if number_2 != 0 and number_2 not in OK and not(number_1 == 0):
            print(number_1 / number_2)
        elif number_2 in zap_num:
            print('На ноль делить нельзя')
    elif calculate == '//':
        if number_2 != 0 and number_2 not in OK and not(number_2 == 0) and str(number_2) is not str(0) :
            print(number_1 // number_2)
        elif number_2 in zap_num:
            print('На ноль делить нельзя')
    elif calculate == '%':
        print(number_1 % number_2)
    elif calculate == '**':
        print(number_1 ** number_2)
    elif calculate == 'сравнить':
        choise = int(input(
            f'Выберите оператор сравнения, с помощью цифры \n1.Равно\n2.Не равно\n3.Больше\n4.Меньше\n5.Больше или равно\n6.Меньше или равно\n'))
        if choise == 1:
            print(number_1 is number_2)
        elif choise == 2:
            print(number_1 != number_2)
        elif choise == 3:
            print(number_1 > number_2)
        elif choise == 4:
            print(number_1 < number_2)
        elif choise == 5:
            print(number_1 >= number_2)
        elif choise == 6:
            print(number_1 <= number_2)
    elif calculate == 'побитовые операторы':
        operator_pobit = str(input('Введите побитовый оператор\n & Побитовое И\n| Побитовое ИЛИ\n^ Побитовое ИСКЛЮЧАЮЩЕЕ ИЛИ\n~ Побитовое НЕ\n<< Побитовый сдвиг влево\n>> Побитовый сдвиг вправо\n'))
        if operator_pobit == '&':
            print(number_1&number_2)
        elif operator_pobit == '|':
            print(number_1|number_2)
        elif operator_pobit == '^':
            print(number_1^number_2)
        elif operator_pobit == '~':
            number_2 = ~number_1
            print(number_2)
        elif operator_pobit == '<<':
            print(number_1<<number_2)
        elif operator_pobit == '>>':
            print(number_1>>number_2)
    elif calculate == 'stop' or calculate == 'exit':
        break


