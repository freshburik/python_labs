#Лабораторная работа по Python № 1 ИУ7-22Б Соколов Сергей 
from time import time
from tkinter import Tk, Button, Label, messagebox, Menu
from lab1_modules import *

numbers = [[], []] #Здесь хранятся вводимые пользователем числа
main_number = [0] #Редактируемое число
action = [''] #Действие
result_bin = ['', ''] #Результат 

#Создание окна
window = Tk() 
window['bg'] = 'seashell2'
window.title('Калькулятор для чисел двоичной системы.')
window.geometry('500x540')
window.resizable(width=False, height=False)


#Функция для показа информации о разработчике
def show_guide():
    messagebox.showinfo("Информация", "Лабораторная работа № 1, ИУ7-22Б Соколов С.К. Сложение, вычитание и умножение вещественных чисел в 2-й системе счисления.")

#Функция для вывода интерфейса
def printing_interface():
    first_num = ''
    for i in range(len(numbers[0])):
        first_num = first_num + numbers[0][i]
    
    second_num = ''
    for i in range(len(numbers[1])):
        second_num = second_num + numbers[1][i]
    if main_number[0] == 0:
        number_one.config(text=first_num+'|', bg="gray65")
        number_two.config(text=second_num, bg="gray85")
    else:
        number_one.config(text=first_num, bg="gray85")
        number_two.config(text=second_num+'|', bg="gray65")
    

    if len(numbers[0]) > 12 or len(numbers[1]) > 12:
        action_place.config(text=action[0], font=('Courier new', 20), anchor='e')
    else:
        action_place.config(text=action[0], font=('Courier new', 20), anchor='w')
    if len(numbers[0]) + len(numbers[1]) != 0:
        click_equal(numbers, action, result_bin)
    else:
        result_bin[0] = ''
    result_place.config(text=(result_bin[0] if len(result_bin[0]) > 0 else ''), font=('Courier new', (result_bin[1] if len(result_bin[1]) > 0 else 0)))

#Функция для ввода "1"
def click_one():
    if len(numbers[main_number[0]]) > 17:
        pass
    else:
        if numbers[main_number[0]] == ['0']:
            numbers[main_number[0]][0] = '1'
        else:
            numbers[main_number[0]].append('1')
    printing_interface()

#Функция для ввода "0"
def click_zero():
    if len(numbers[main_number[0]]) > 17:
        pass
    else:
        if (numbers[main_number[0]] == ['-', '0']) or (numbers[main_number[0]] == ['0']):
            numbers[main_number[0]].append('.')
        numbers[main_number[0]].append('0')
    printing_interface()

#Функция для смены редактируемого числа
def click_change(x):
    if x < 2:
        main_number[0] = x
    else:
        if main_number[0] == 0:
            main_number[0] = 1
        else:
            main_number[0] = 0
    printing_interface()
11
#Функция для ввода "."
def click_mark():
    if len(numbers[main_number[0]]) > 16:
        pass
    else:
        if len(numbers[main_number[0]]) == 0:
            numbers[main_number[0]].append('0')
            numbers[main_number[0]].append('.')
        elif '.' in numbers[main_number[0]]:
            pass
        else:
            numbers[main_number[0]].append('.') 
    if (len(numbers[main_number[0]]) > 15) and (numbers[main_number[0]][-1] == '.'):
        numbers[main_number[0]].append('0')
    printing_interface()

#Функция для ввода "+"
def click_plus():
    if numbers[main_number[0]] == ['-']:
        numbers[main_number[0]].pop()
        if main_number[0] == 0:
            pass
        elif main_number[0] == 1:
            pass
    else:
        if main_number[0] == 0:
            main_number[0] = 1
        action[0] = '+'
    printing_interface()

#Функция для ввода "-"
def click_minus():
    if not(numbers[main_number[0]]):
        numbers[main_number[0]].append('-')

    else:
        if main_number[0] == 0:
            main_number[0] = 1
        action[0] = '-'
    printing_interface()

#Функция для ввода "*"
def click_prod():
    if main_number[0] == 0:
            main_number[0] = 1
    action[0] = '*'
    printing_interface()   

#Функция для удаления одного символа
def click_delete():
    if len(numbers[main_number[0]]) != 0:
        numbers[main_number[0]].pop()
    elif len(numbers[main_number[0]]) == 0 and (main_number[0] == 1):
        action[0] = ''
        main_number[0] = 0
    elif len(numbers[0]) + len(numbers[1]) == 0:
        result_place.config(text='', font=('Courier new', 20))
    printing_interface()
    
#Функция для очистки строки
def click_clear():
    numbers[main_number[0]] = []
    printing_interface()

#Функция для очистки всех строк
def click_clear_all(i):
    if (i > 0):
        if (len(numbers[0]) + len(numbers[1]) == 0):
            pass
        elif (result_bin[0] != 'Число длинное.'):
            numbers[0] = []
            for i in range(len(result_bin[0])):
                numbers[0].append((result_bin[0])[i])

            result_bin[0] = ['']
            numbers[1] = []
            action[0] = []
            main_number[0] = 1
            
        elif (result_bin[0] == 'Число длинное.'):
            numbers[0] = []
            result_bin[0] = ['']
            numbers[0] = []
            numbers[1] = []
            action[0] = []
            main_number[0] = 0
            result_place.config(text='', font=('Courier new', 20))
    else:
        numbers[0] = []
        result_bin[0] = ['']
        numbers[0] = []
        numbers[1] = []
        action[0] = []
        main_number[0] = 0
        result_place.config(text='', font=('Courier new', 20))
    printing_interface()

#Функция для вывода результата
def click_result():
    click_clear_all(1)
    main_number[0] = 0
    printing_interface()

#Функция для обработки ввода с клавиатуры
def on_the_click(event):
    if event.char == '1':
        click_one()
    elif event.char in ['0', '2']:
        click_zero()
    elif (event.char == '+'):
        click_plus()
    elif (event.char == '-'):
        click_minus()
    elif (event.char == '='):
        click_result()
    elif event.char in ['С', 'C', 'c', 'с', ' ']:
        click_change(2)
    elif (event.char == '*'):
        click_prod()
    elif (event.char == '.'):
        click_mark()        
    elif event.char in ['Й', 'Q', 'q', 'й', ' ']:
        click_delete()  
    elif event.char in ['Ц', 'ц', 'W', 'w']:
        click_clear()
    elif event.char in ['У', 'у', 'E', 'e']:
        click_clear_all(0)


#Считывание нажатий с клавиатуры
window.bind('<Key>', on_the_click)

#Кнопки для отображения чисел
number_one = Button(window, font=('Courier new', 20), anchor='w', bg="gray65", command=lambda: click_change(0))
number_two = Button(window, font=('Courier new', 20), anchor='w', bg="gray85", command=lambda: click_change(1))

#Кнопки для редактирования чисел
button_one = Button(window, text='1', font=('Courier new', 20), bg="gray85", command=click_one)
button_zero = Button(window, text='0', font=('Courier new', 20), bg="gray85", command=click_zero)
button_change = Button(window, text='Change', font=('Courier new', 17), bg="AntiqueWhite3", command=lambda: click_change(2))
button_mark = Button(window, text='.', font=('Courier new', 25), bg="gray85", command=click_mark)

#Кнопки для редактирования действий
button_plus = Button(window, text='+', font=('Courier new', 25), bg="gray65", command=click_plus)
button_minus = Button(window, text='-', font=('Courier new', 25), bg="gray65", command=click_minus)
button_prod = Button(window, text='*', font=('Courier new', 25), bg="gray65", command=click_prod)

#Кнопки для отображения результата
button_equal = Button(window, text='=', font=('Courier new', 25), bg="salmon2", command=click_result)
result_place = Button(window, text='Результат.', font=('Courier new', 20), bg="salmon2", anchor='w', command=click_result)

#Кнопки для очистки содержимого
button_delete = Button(window, text='<', font=('Courier new', 20), bg="AntiqueWhite3", command=click_delete)
button_clear = Button(window, text='<<<', font=('Courier new', 20), bg="AntiqueWhite3", command=click_clear)
button_clear_all = Button(window, text='Clear', font=('Courier new', 17), bg="AntiqueWhite3", command=lambda: click_clear_all(0))

#Кнопки для отображения разработчика
button_guide = Button(window, text='?', font=('Courier new', 30), bg="AntiqueWhite3", command=show_guide)

menu = Menu(window)
menu.add_command(label='Help', command=show_guide)
entry_menu = Menu(menu)
menu.add_cascade(label='Enter', menu=entry_menu)
entry_menu.add_command(label='Enter 0', command=click_one)
entry_menu.add_command(label='Enter 1', command=click_zero)
entry_menu.add_command(label='Enter +', command=click_plus)
entry_menu.add_command(label='Enter -', command=click_minus)
entry_menu.add_command(label='Enter *', command=click_prod)
entry_menu.add_command(label='Enter =', command=click_equal)
clear_menu = Menu(menu)
menu.add_cascade(label='Clear', menu=clear_menu)
clear_menu.add_command(label='Delete Simbol', command=click_minus)
clear_menu.add_command(label='Clear Line', command=click_prod)
clear_menu.add_command(label='Clear All', command=click_equal)

window.config(menu=menu)


#Отображение кнопок
equal = Label(window, text=('=' * 12), font=('Courier new', 30), anchor='w', bg='seashell2')
equal.place(width=600*0.55, height=600*0.03, x=600*0.055, y=600*0.35)
action_place = Label(window, text='Действие.', font=('Courier new', 20), anchor='w', bg='seashell2')
action_place.place(width=600*0.25, x=600*0.06, y=600*0.175)

number_one.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.1)
number_two.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.25)

button_one.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.54)
button_zero.place(width=600*0.1, height=600*0.1, x=600*0.16, y=600*0.54)
button_mark.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.65)

button_plus.place(width=600*0.1, height=600*0.1, x=600*0.16, y=600*0.65)
button_minus.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.76)
button_prod.place(width=600*0.1, height=600*0.1, x=600*0.16, y=600*0.76)

button_equal.place(width=600*0.15, height=600*0.1, x=600*0.275, y=600*0.76)
result_place.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.4)

button_change.place(width=600*0.15, height=600*0.1, x=600*0.4425, y=600*0.54)
button_delete.place(width=600*0.1, height=600*0.1, x=600*0.275, y=600*0.65)
button_clear.place(width=600*0.15, height=600*0.1, x=600*0.385, y=600*0.65)
button_clear_all.place(width=600*0.15, height=600*0.1, x=600*0.275, y=600*0.54) 

button_guide.place(width=600*0.1, height=600*0.1, x=600*0.64, y=600*0.1)

#Имя разработчика
name = Label(window, text='Соколов С.К.', font=('Courier new', 25), anchor='w', bg='seashell2')
name.place(width=600*0.5, height=600*0.075, x=600*0.43, y=600*0.75, )
group = Label(window, text='ИУ7-22Б.', font=('Courier new', 25), anchor='w', bg='seashell2')
group.place(width=600*0.5, height=600*0.075, x=600*0.565, y=600*0.81)

window.mainloop() 

