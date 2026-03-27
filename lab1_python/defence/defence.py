#Лабораторная работа по Python № 1 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Frame, Label, messagebox, Menu
from defence_lab1_modules import *

numbers = [] #Здесь хранятся вводимые пользователем числа
result_bin = ['', ''] #Результат 

#Создание окна
window = Tk() 
window.title('Калькулятор для перевода из двоичной системы счисления')
window.geometry('500x540')
window.resizable(width=False, height=False)


#Функция для показа информации о разработчике
def show_guide():
    messagebox.showinfo("Информация", "Защита Лаб. Работы № 1, ИУ7-22Б Соколов С.К. Перевод из двоичной системы счиления в шестнадцатеричную.")

#Функция для вывода интерфейса
def printing_interface():
    first_num = ''
    for i in range(len(numbers)):
        first_num = first_num + numbers[i]
    number_one.config(text=first_num+'|')


    if len(numbers) != 0 and numbers != ['-']:
        
        result_place.config(text=transfer(numbers), font=('Courier new', 20), anchor='w')
    else:
        result_bin[0] = ''
        result_place.config(text='', font=('Courier new', 20), anchor='w')

#Функция для ввода "1"
def click_one():
    if len(numbers) > 17:
        pass
    else:
        if numbers == ['0']:
            numbers.append('1')
        else:
            numbers.append('1')
    printing_interface()

#Функция для ввода "0"
def click_zero():
    if len(numbers) > 17:
        pass
    else:
        if (numbers == ['-', '0']) or (numbers == ['0']):
            numbers.append('.')
        numbers.append('0')
    printing_interface()

#Функция для ввода "."
def click_mark():
    if len(numbers) > 16:
        pass
    else:
        if len(numbers) == 0:
            numbers.append('0')
            numbers.append('.')
        elif '.' in numbers:
            pass
        else:
            numbers.append('.') 
    if (len(numbers) > 15) and (numbers[-1] == '.'):
        numbers.append('0')
    printing_interface()

#Функция для ввода "+"
def click_plus():
    if numbers == ['-']:
        numbers.pop()
    printing_interface()

#Функция для ввода "-"
def click_minus():
    if not(numbers):
        numbers.append('-')
    printing_interface()


#Функция для удаления одного символа
def click_delete():
    if len(numbers) != 0:
        numbers.pop()
    elif len(numbers) == 0:
        result_place.config(text='', font=('Courier new', 20))
    printing_interface()
    
#Функция для очистки строки
def click_clear():
    while len(numbers) > 0:
        numbers.pop()
    printing_interface()

#Функция для очистки всех строк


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
    elif (event.char == '.'):
        click_mark()        
    elif event.char in ['Й', 'Q', 'q', 'й', ' ']:
        click_delete()  
    elif event.char in ['Ц', 'ц', 'W', 'w']:
        click_clear()



#Считывание нажатий с клавиатуры
window.bind('<Key>', on_the_click)

#Кнопки для отображения чисел
number_one = Button(window, font=('Courier new', 20), anchor='w')

#Кнопки для редактирования чисел
button_one = Button(window, text='1', font=('Courier new', 20), command=click_one)
button_zero = Button(window, text='0', font=('Courier new', 20), command=click_zero)
button_mark = Button(window, text='.', font=('Courier new', 25), command=click_mark)

#Кнопки для редактирования действий
button_plus = Button(window, text='+', font=('Courier new', 25), command=click_plus)
button_minus = Button(window, text='-', font=('Courier new', 25), command=click_minus)

#Кнопки для отображения результата
result_place = Button(window, text='Результат.', font=('Courier new', 20), anchor='w')
#Кнопки для очистки содержимого
button_delete = Button(window, text='<', font=('Courier new', 20), command=click_delete)
button_clear = Button(window, text='<<<', font=('Courier new', 20), command=click_clear)




number_one.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.1)

button_one.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.54)
button_zero.place(width=600*0.1, height=600*0.1, x=600*0.16, y=600*0.54)
button_mark.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.65)

button_plus.place(width=600*0.1, height=600*0.1, x=600*0.16, y=600*0.65)
button_minus.place(width=600*0.1, height=600*0.1, x=600*0.05, y=600*0.76)


result_place.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.32)


button_delete.place(width=600*0.1, height=600*0.1, x=600*0.275, y=600*0.54)
button_clear.place(width=600*0.15, height=600*0.1, x=600*0.275, y=600*0.65)




window.mainloop() 

