# Лабораторная работа по Python № 2 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Frame, Label, messagebox, Menu, Entry, ttk, BOTH, END
import numpy as np
from math import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from scipy.optimize import fsolve, minimize
# Создание окна
window = Tk() 
window.title('Уточнение корней методом хорд')
window.geometry('1300x800')
window.resizable(width=False, height=False)

def input_for_float(char):
    return (char.isdigit() or (char in "-.e"))

def input_for_int(char):
    return char.isdigit() 

def f(x):
    return eval("lambda x: " + for_function.get())(x)

def chord_method(x0, x1, eps, Nmax, m):
    for n in range(Nmax):
        f_x0 = f(x0)
        f_x1 = f(x1)

        if np.isclose(f_x0, 0, atol=eps):
            return [m, f"{x0:<10.5}" + f"{x1:<10.5}", x0, f(x0), n]
        if np.isclose(f_x1, 0, atol=eps):
            return [m, f"{x0:<10.5}" + f"{x1:<10.5}", x1, f(x1), n]

        x_new = (x0 * f_x1 - x1 * f_x0) / (f_x1 - f_x0)

        if np.isclose(x_new, x0, atol=eps) or np.isclose(x_new, x1, atol=eps):
            return [m, f"{x0:<10.5}" + f"{x1:<10.5}", f"{x_new:<10.5}", f"{f(x_new):<10.5}", n]

        if f(x0) * f(x_new) < 0:
            x1 = x_new
        else:
            x0 = x_new

    raise ValueError("Метод не сошелся за заданное количество итераций")

def find_roots(a, b, h, eps, Nmax):
    roots = []
    x = a
    n = 1
    while x < b:
        x1 = min(x + h, b)
        if f(x) * f(x1) < 0:
            root = chord_method(x, x1, eps, Nmax, n)
            roots.append(root)
            n += 1
        x = x1
    return roots

def find_extrema_and_inflection_points(a, b):
    x_vals = np.linspace(a, b, 1000)
    f_vals = f(x_vals)

    # Находим производную
    f_prime = np.gradient(f_vals, x_vals)
    f_double_prime = np.gradient(f_prime, x_vals)

    # Находим экстремумы (где первая производная равна нулю)
    extrema_x = x_vals[np.isclose(f_prime, 0, atol=1e-5)]
    extrema_y = f(extrema_x)

    # Находим точки перегиба (где вторая производная равна нулю)
    inflection_x = x_vals[np.isclose(f_double_prime, 0, atol=1e-5)]
    inflection_y = f(inflection_x)

    return extrema_x, extrema_y, inflection_x, inflection_y

def plot_function(a, b):
    x_vals = np.linspace(a, b, 1000)
    y_vals = [f(x) for x in x_vals]

    roots = find_roots(a, b, 0.1, 1e-5, 100)
    root_x = [root[2] for root in roots]
    root_y = [f(float(root)) for root in root_x]

    extrema_x, extrema_y, inflection_x, inflection_y = find_extrema_and_inflection_points(a, b)

    plt.figure(figsize=(10, 6))
    plt.plot(x_vals, y_vals, label='f(x)', color='blue')
    plt.scatter(root_x, root_y, color='red', label='Корни', zorder=5)
    plt.scatter(extrema_x, extrema_y, color='green', label='Экстремумы', zorder=5)
    plt.scatter(inflection_x, inflection_y, color='orange', label='Точки перегиба', zorder=5)
    plt.axhline(0, color='black', lw=0.5, ls='--')
    plt.axvline(0, color='black', lw=0.5, ls='--')
    plt.title('График функции')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.legend()
    plt.grid()
    plt.show()

def calculations():
    x_start = float(for_start.get())
    x_end = float(for_end.get())
    epsilon = float(for_epsilon.get())
    step = float(for_step.get())
    iterations = int(for_iterations.get())
    try:
        new_roots = find_roots(x_start, x_end, step, epsilon, iterations)
            
        columns = ("№ корня", "[Xa;Xb]", "x'", "f(x')", "Количество итераций", "Код ошибки")
        tree = ttk.Treeview(columns=columns, show="headings")
        tree.place(x=600*0.05, y=525)
            
        tree.heading("№ корня", text="№ корня")
        tree.heading("[Xa;Xb]", text="[Xa;Xb]")
        tree.heading("x'", text="x'")
        tree.heading("f(x')", text="f(x')")
        tree.heading("Количество итераций", text="Количество итераций")
        tree.heading("Код ошибки", text="Код ошибки")
            
        for root in new_roots:
            tree.insert("", END, values=root)

        # Построение графика
        plot_function(x_start, x_end)

    except ValueError as e:
        messagebox.showerror("Ошибка", str(e))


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