#Функция для перевода части числа в двоичный вид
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

def to_bin(x: "str", i: "int"):
    number = ''
    if i == 0:
        x = int(x)
        while x > 0:
            number = str(x % 2) + number 
            x //= 2
        if number == '':
            number = '0'
    elif i == 1:
        x = '0.' + x
        x = float(x)
        for i in range(20):
            number = number + (str(x * 2))[0]
            if (str(x * 2))[0] != '-':
                x = x * 2 - int((str(x * 2))[0])
    return number

#Функция для обработки результата
def click_equal(numbers: 'list', action: 'list', result_bin: 'list'):
    if action[0] in '+-':
        num_1 = ''
        for i in range(len(numbers[0])):
            num_1 = num_1 + numbers[0][i]

        num_2 = '' 
        for i in range(len(numbers[1])):
            num_2 = num_2 + numbers[1][i]


        if (len(action[0]) + len(num_1) + len(num_2) == 0) or ((len(num_1) != 0) and (len(num_2) != 0) and (len(action[0]) == 0)):
            result_bin[0] = ''
        elif action[0] == '' and ((num_1 != '-') or (num_2 != '-')):
            if len(num_1) != 0 and len(num_2) == 0:
                result_bin[0] = num_1
            elif len(num_1) == 0 and len(num_2) != 0:
                result_bin[0] = num_2
            else:
                result_bin[0] = ''
        elif len(num_1) == 0 and ((num_1 != '-') or (num_2 != '-')):
            if len(num_2) == 0:
                result_bin[0] = ''
            else:
                result_bin[0] = num_2
        elif len(num_2) == 0 and ((num_1 != '-') or (num_2 != '-')):
            result_bin[0] = num_1
        
        else:
            if num_1[0] == '-':
                znak_1 = -1
                num_1 = num_1[1:]
            else:
                znak_1 = 1

            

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
            result_bin[0] = result
    """
        first_num = ''
        second_num = ''
        for i in numbers[0]:
            first_num = first_num + i
        for j in numbers[1]:
            second_num = second_num + j
        if (len(action[0]) + len(first_num) + len(second_num) == 0) or ((len(first_num) != 0) and (len(second_num) != 0) and (len(action[0]) == 0)):
            result_bin[0] = ''
        elif action[0] == '':
            if len(first_num) != 0 and len(second_num) == 0:
                result_bin[0] = first_num
            elif len(first_num) == 0 and len(second_num) != 0:
                result_bin[0] = second_num
            else:
                result_bin[0] = ''
        elif len(first_num) == 0:
            if len(second_num) == 0:
                result_bin[0] = ''
            else:
                result_bin[0] = second_num
        elif len(second_num) == 0:
            result_bin[0] = first_num
        else:
            first_num_ten = 0
            is_negative = ('-') in first_num
            if is_negative == True:
                first_num = first_num[1:]
            parts = first_num.split('.')
            for i in range(len(parts[0])):
                first_num_ten += int(((parts[0])[::-1])[i]) * (2 ** i)
            if len(parts) > 1:
                for i in range(len(parts[1])):
                    first_num_ten += int((parts[1])[i]) * (2 ** (i * (-1) - 1))
            if is_negative:
                first_num_ten *= (-1)
            second_num_ten = 0
            is_negative = ('-') in second_num
            if is_negative == True:
                second_num = second_num[1:]
            parts = second_num.split('.')
            for i in range(len(parts[0])):
                second_num_ten += int(((parts[0])[::-1])[i]) * (2 ** i)
            if len(parts) > 1:
                for i in range(len(parts[1])):
                    second_num_ten += int((parts[1])[i]) * (2 ** (i * (-1) - 1))
            if is_negative:
                second_num_ten *= (-1)
            if action[0] == '-':
                second_num_ten *= (-1)
            result = 0

            if action[0] == '+' or action[0] == '-':
                result = first_num_ten + second_num_ten
            elif action[0] == '*':
                result = first_num_ten * second_num_ten
            
            result = str(result)
            
            result_bin[0] = ''
            
            if '-' in result:
                is_negative = True
                result = (result)[1:]
            else:
                is_negative = False
            parts = result.split('.')
            result_bin[0] = to_bin(parts[0], 0)
            if len(parts) > 1:
                result_bin[0] = result_bin[0] + '.' + to_bin(parts[1], 1)
            result_bin[0] = (is_negative * '-') + result_bin[0] """
    if len(result_bin[0]) > 0:
        if '.' in result_bin[0]:
            k = 0
            for i in (result_bin[0])[::-1]:
                if i == '0':
                    k += 1
                else:
                    break
            result_bin[0] = (result_bin[0])[:len(result_bin[0]) - k]
        if (result_bin[0])[-1] == '.':
            result_bin[0] = result_bin[0] + '0'
        if ('.' in result_bin[0] and len(result_bin[0]) > 18) or ('.' not in result_bin[0] and len(result_bin[0]) > 18):
            result_bin[0] = 'Число длинное.'
            result_bin[1] = str(17)
        else:
            result_bin[1] =  str(20)