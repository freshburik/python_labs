#Функция для перевода части числа в двоичный вид
def transfer(array: "list"):
    is_negative = 0
    number = ''
    for i in range(len(array)):
        number = number + array[i]
    if number[0] == '-':
        is_negative = 1
        number = number[1:]
    parts = number.split('.')
    if len(parts) == 1: 
        parts.append('0000')
    elif parts[1] == '':
        parts[1] = ('0000')
    alphabet_bin = ['0000', '0001', '0010', '0011', '0100', '0101', '0110', '0111',\
                     '1000', '1001', '1010', '1011', '1100', '1101', '1110', '1111']    
    alphabet_hex = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',\
                    'A', 'B', 'C', 'D', 'E', 'F']

    while True:
        if len(parts[0]) % 4 != 0:
            parts[0] = '0' + parts[0]
        else:
            break
    while True:
        if len(parts[1]) % 4 != 0:
            parts[1] = parts[1] + '0'
        else:
            break
    
    result_whole = ''
    result_fract = ''
    result_hex = ''
    for i in range(0, len(parts[0]), 4):
        result_whole = result_whole + alphabet_hex[(alphabet_bin.index(parts[0][i:i+4]))]
    for i in range(0, len(parts[1]), 4):
        result_fract = result_fract + alphabet_hex[(alphabet_bin.index(parts[1][i:i+4]))]
    result_hex = (is_negative * '-') + result_whole + '.' + result_fract
    if len(result_hex) > 0:
        if '.' in result_hex:
            k = 0
            for i in (result_hex)[::-1]:
                if i == '0':
                    k += 1
                else:
                    break
            result_hex = (result_hex)[:len(result_hex) - k]
        if (result_hex)[-1] == '.':
            result_hex = result_hex + '0'
    return(result_hex)
