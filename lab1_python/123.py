numbers = [['-', '1', '.', '1', '1', '1'], ['-', '1', '0', '.', '1', '1']]
action = ['-']
def to_bin(x: "str", i: "int"):
    number = ''
    if i == 0:
        x = int(x)
        while x > 0:
            number = number + str(x % 2)
            x //= 2
    elif i == 1:
        x = '0.' + x
        x = int(x)
        for i in range(5):
            number = number + (str(x * 2))[0]
            x = x * 2 - int((str(x * 2))[0])


    return number
def click_equal():
    first_num = ''
    second_num = ''
    for i in numbers[0]:
        first_num = first_num + i
    for j in numbers[1]:
        second_num = second_num + j
    print()
    if len(first_num) == 0:
        if len(second_num) == 0:
            print('')
        else:
            print(second_num)
    elif len(second_num) == 0:
        print(first_num)
    else:
        first_num_ten = 0
        is_negative = ('-') in first_num
        if is_negative == True:
            first_num = first_num[1:]
        parts = first_num.split('.')
        for i in range(len(parts[0])):
            first_num_ten += int(((parts[0])[::-1])[i]) * (2 ** i)
        for i in range(len(parts[1])):
            first_num_ten += int((parts[1])[i]) * (2 ** (i * (-1) - 1))
        if is_negative:
            first_num_ten *= (-1)
        print(first_num_ten)

        second_num_ten = 0
        is_negative = ('-') in second_num
        if is_negative == True:
            second_num = second_num[1:]
        parts = second_num.split('.')
        for i in range(len(parts[0])):
            second_num_ten += int(((parts[0])[::-1])[i]) * (2 ** i)
        for i in range(len(parts[1])):
            second_num_ten += int((parts[1])[i]) * (2 ** (i * (-1) - 1))
        if is_negative:
            second_num_ten *= (-1)
        if action[0] == '-':
            second_num_ten *= (-1)
        print(second_num_ten)

        result = 0

        if action[0] == '+' or action[0] == '-':
            result = first_num_ten + second_num_ten
        elif action[0] == '*':
            result = first_num_ten * second_num_ten
        
        print(result)
        result = str(result)
        result_ten = ''
        is_negative = ('-') in result
        parts = result.split('.')
        result_ten = to_bin(parts[0], 0)
        if parts[1]:
            result_ten = result_ten + '.' + to_bin(parts[1], 1)
        result_ten = is_negative * '-' + result_ten
        print(result_ten)
click_equal()
