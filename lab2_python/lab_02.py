#Лабораторная работа по Python № 2 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Frame, Label, messagebox, Menu, Entry, ttk, BOTH, END
import numpy as np
from math import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from lab_02_modules import *
import sympy as sp
#Создание окна

window = Tk() 
window.title('Уточнение корней методом хорд')
window.geometry('1300x800')
window.resizable(width=False, height=False)

def input_for_float(char):
    # Проверяем, является ли введённый символ цифрой
    return (char.isdigit() or (char in "-.e"))

def input_for_int(char):
    # Проверяем, является ли введённый символ цифрой
    return char.isdigit() 

def f(x):
    # Функция, которая будет вычисляться. Заменяется на ввод пользователя.
    return eval(for_function.get())

def calculate_first_derivative(x: "float"):
# Значение первой производной
    formula = for_function.get()
    x_str = sp.symbols("x")
    first_formula = str(sp.diff(formula, x_str))
    result_func = eval("lambda x: " + first_formula)
    return result_func(x)

def calculate_second_derivative(x: "float"):
# Значение второй производной
    formula = for_function.get()
    x_str = sp.symbols("x")
    first_formula = str(sp.diff(formula, x_str))
    second_formula = str(sp.diff(first_formula, x_str))
    result_func = eval("lambda x: " + second_formula)
    return result_func(x)

def plot_function(a, b, roots, first_roots, second_roots):
# График функции

    x = np.linspace(a, b, 300)
    y = [f(x) for x in x]
    formula = for_function.get()

    plt.figure(figsize=(10, 5))
    plt.plot(x, y, label="f(x) = " + str(formula))

    #  Корни                                                                                                                                                                                                 #комеентарии не как у Влада если чё
    for root_info in roots:
        plt.plot(float(root_info[2]), f(float(root_info[2])), 'ro')

    # Точки экстремума функции
    for first_root_info in first_roots:
        plt.plot(float(first_root_info[2]), f(float(first_root_info[2])), 'go')

    # Точки перегиба функции
    for second_root_info in second_roots:
        plt.plot(float(second_root_info[2]), f(float(second_root_info[2])), 'bo')

    plt.axhline(0, color='black', lw=0.5, ls='--')
    plt.axvline(0, color='black', lw=0.5, ls='--')
    plt.title('График функции и ее корни')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid()
    plt.show()


def calculations():
    # Получаем значение из Entry и сохраняем его в переменную

    x_start = float(for_start.get())
    x_end = float(for_end.get())
    epsilon = float(for_epsilon.get())
    step = float(for_step.get())
    iterations = int(for_iterations.get())
    try:

            
        new_roots = find_roots(x_start, x_end, step, epsilon, iterations, f)
            
        # определяем столбцы

        columns = ("№ корня", "[Xa;Xb]", "x'", "f(x')", "Количество итераций", "Код ошибки")
            
        tree = ttk.Treeview(columns=columns, show="headings")
        tree.place(x=600*0.05, y=525)
            
        # определяем заголовки
        tree.heading("№ корня", text="№ корня")
        tree.heading("[Xa;Xb]", text="[Xa;Xb]")
        tree.heading("x'", text="x'")
        tree.heading("f(x')", text="f(x')")
        tree.heading("Количество итераций", text="Количество итераций")
        tree.heading("Код ошибки", text="Код ошибки")
        # добавляем данные
        for root in new_roots:
            tree.insert("", END, values=root)      

        calculate_first_derivatives = find_roots(x_start, x_end, step, epsilon, iterations, calculate_first_derivative)
            
        calculate_second_derivatives = find_roots(x_start, x_end, step, epsilon, iterations, calculate_second_derivative)
            
        plot_function(x_start, x_end, new_roots, calculate_first_derivatives, calculate_second_derivatives)

    except ValueError as e:
        print('Ошибачка')

    

validate_float = (window.register(input_for_float), '%S')
validate_int = (window.register(input_for_int), '%S')



# Отрисовка входящих данных
for_function = Entry(window, font=('Courier new', 20), width=30)
for_function.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.1)
(Label(window, text='Функция', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=400*0.075, x=600*0.05, y=20)

for_start = Entry(window, font=('Courier new', 20), width=30, validate='key', validatecommand=validate_float)
for_start.place(width=600*0.5, height=600*0.075, x=600*0.05, y=1400*0.1)
(Label(window, text='Начало отрезка', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=145*0.75)

for_end = Entry(window, font=('Courier new', 20), width=30, validate='key', validatecommand=validate_float)
for_end.place(width=600*0.5, height=600*0.075, x=600*0.05, y=2200*0.1)
(Label(window, text='Конец отрезка', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=250*0.75)

for_step = Entry(window, font=('Courier new', 20), width=30, validate='key', validatecommand=validate_float)
for_step.place(width=600*0.5, height=600*0.075, x=600*0.05, y=3000*0.1)
(Label(window, text='Шаг', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=360*0.75)

for_epsilon = Entry(window, font=('Courier new', 20), width=30, validate='key', validatecommand=validate_float)
for_epsilon.place(width=600*0.5, height=600*0.075, x=600*0.05, y=3800*0.1)
(Label(window, text='Погрешность', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=470*0.75)

for_iterations = Entry(window, font=('Courier new', 20), width=30, validate='key', validatecommand=validate_int)
for_iterations.place(width=600*0.5, height=600*0.075, x=600*0.05, y=4600*0.1)
(Label(window, text='Кол-во итераций', font=('Courier new', 20), anchor='w')).place(width=1000*0.5, height=300*0.075, x=600*0.05, y=570*0.75)

for_calculations = Button(window, text='=', font=('Courier new', 100), bg='salmon2', command=calculations)
for_calculations.place(width=900, height=450, x=350, y=60)

window.mainloop() 