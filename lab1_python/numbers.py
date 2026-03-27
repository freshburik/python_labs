numbers = [['1', '1'], ['-', '0', '.', '1']]
action = ['']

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
        print(first_num, second_num)
    first_num_ten = 0
    second_num_ten = 0

click_equal()
