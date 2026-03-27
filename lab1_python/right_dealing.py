numbers = [['1', '1', '0', '1', '.', '0'], ['1', '1', '.', '1', '1']]
action = ['-']
def plus(num_1, num_2):

    whole_1 = num_1.split('.')[0]
    fract_1 = '0'
    if len(num_1.split('.')) > 1:
        fract_1 = (num_1.split('.'))[1]

    whole_2 = num_2.split('.')[0]
    fract_2 = '0'
    if len(num_2.split('.')) > 1:
        fract_2 = (num_2.split('.'))[1]



    whole_1 = '0' * (max(len(whole_1), len(whole_2)) - len(whole_1)) + whole_1
    whole_2 = '0' * (max(len(whole_1), len(whole_2)) - len(whole_2)) + whole_2

    fract_1 = fract_1 + '0' * (max(len(fract_1), len(fract_2)) - len(fract_1))
    fract_2 = fract_2 + '0' * (max(len(fract_1), len(fract_2)) - len(fract_2))


    carry = 0
    frac_result = ''
    for digit1, digit2 in zip(reversed(fract_1), reversed(fract_2)):
        total = int(digit1) + int(digit2) + carry
        if total >= 2:
            carry = 1
            total -= 2
        else:
            carry = 0
        frac_result = str(total) + frac_result
    carry_all = carry

    whole_result = ''
    for digit1, digit2 in zip(reversed(whole_1), reversed(whole_2)):
        total = int(digit1) + int(digit2) + carry + carry_all
        if total >= 2:
            carry = 1
            total -= 2
        else:
            carry = 0
        carry_all = 0
        whole_result = str(total) + whole_result
    
    if carry:
        whole_result = ('1') + whole_result

    result = whole_result + '.' + frac_result

    return result

def minus(num_1, num_2):

    whole_1 = num_1.split('.')[0]
    fract_1 = '0'
    if len(num_1.split('.')) > 1:
        fract_1 = (num_1.split('.'))[1]

    whole_2 = num_2.split('.')[0]
    fract_2 = '0'
    if len(num_2.split('.')) > 1:
        fract_2 = (num_2.split('.'))[1]



    whole_1 = '0' * (max(len(whole_1), len(whole_2)) - len(whole_1)) + whole_1
    whole_2 = '0' * (max(len(whole_1), len(whole_2)) - len(whole_2)) + whole_2

    fract_1 = fract_1 + '0' * (max(len(fract_1), len(fract_2)) - len(fract_1))
    fract_2 = fract_2 + '0' * (max(len(fract_1), len(fract_2)) - len(fract_2))

     # Вычитание дробных частей
    borrow = 0
    frac_result = []
    for digit1, digit2 in zip(reversed(fract_1), reversed(fract_2)):
        total = int(digit1) - int(digit2) - borrow
        if total < 0:
            borrow = 1
            total += 2
        else:
            borrow = 0
        frac_result.append(str(total))
    
    borrow_all = borrow
    borrow = 0
    int_result = []
    for digit1, digit2 in zip(reversed(whole_1), reversed(whole_2)):
        total = int(digit1) - int(digit2) - borrow - borrow_all
        if total < 0:
            borrow = 1
            total += 2
        else:
            borrow = 0
        borrow_all = 0
        int_result.append(str(total))
    while len(int_result) > 1 and int_result[-1] == '0':
        int_result.pop()

    int_result.reverse()
    frac_result.reverse()
    result = ''.join(int_result) + "." + ''.join(frac_result).rstrip('0') if frac_result else ''.join(int_result) + ".0"
    return result

def calculate(x1, x2, action):
    num_1 = ''
    for i in range(len(x1)):
        num_1 = num_1 + numbers[0][i]

    if num_1[0] == '-':
        znak_1 = -1
        num_1 = num_1[1:]
    else:
        znak_1 = 1

    num_2 = '' 
    for i in range(len(x2)):
        num_2 = num_2 + numbers[1][i]

    if num_2[0] == '-':
        znak_2 = -1
        num_2 = num_2[1:]
    else:
        znak_2 = 1

    #Проверка действия
    if action == '-':
        znak_2 *= (-1)
    
    if znak_1 == 1 and znak_2 == 1:
        result = plus(num_1, num_2)
    # Если оба отрицательны, складываем и дорисовываем минус
    elif znak_1 == -1 and znak_2 == -1:
        result = "-" + plus(num_1, num_2)
    # Если знаки разные, вычитаем из большего по модулю меньшее и дорисовываем его знак
    else:
        if abs(float(num_1)) >= abs(float(num_2)):
            result = "-" + minus(num_1, num_2) if znak_1 == -1 else minus(num_1, num_2)
        else:
            result = "-" + minus(num_2, num_1) if znak_2 == -1 else minus(num_2, num_1)
    
    result = result + "0" if result[-1] == "." else result
    print(result)
    return result

calculate(numbers[0], numbers[1], action[0])
