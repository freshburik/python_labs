numbers = [[], []]
o1 = '0.11'
o2 = '111'
for i in range(len(o1)):
    numbers[0].append(o1[i])
for i in range(len(o2)):
    numbers[1].append(o2[i])
print(numbers)
action = ['-']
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
        for i in range(6):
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
            result_bin = ''
        else:
            result_bin = second_num
    elif len(second_num) == 0:
        result_bin = first_num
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
        print(first_num_ten)
        print(second_num_ten)
        print()
        result = 0

        if action[0] == '+' or action[0] == '-':
            result = first_num_ten + second_num_ten
        elif action[0] == '*':
            result = first_num_ten * second_num_ten
        
        result = str(result)
        result_bin = ''
        is_negative = ('-') in result
        parts = result.split('.')
        result_bin = to_bin(parts[0], 0)
        if len(parts) > 1:
            result_bin = result_bin + '.' + to_bin(parts[1], 1)
        result_bin = is_negative * '-' + result_bin
        if '.' in result_bin:
            k = 0
            for i in result_bin[::-1]:
                if i == '0':
                    k += 1
                else:
                    break
            result_bin = result_bin[:len(result_bin) - k]
        print(result_bin)
click_equal()
