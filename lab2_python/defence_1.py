#Лабораторная работа по Python № 2 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Frame, Label, messagebox, Menu, Entry, ttk, BOTH, END
import numpy as np
from math import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sympy as sp


window = Tk() 
window.title('Уточнение корней методом хорд')
window.geometry('600x400')
window.resizable(width=False, height=False)

def f(x):
    return eval(first_for_function.get())

def g(x):
    return eval(second_for_function.get())

def f_minus_g(x):
    return eval (first_for_function.get() + '-' + second_for_function.get())

def chord_method(x0, x1, eps, Nmax, m, f):
    x_start = x0
    x_end = x1

    for n in range(Nmax):
        
        f_x0 = f(x0)
        f_x1 = f(x1)
        if np.isclose(f_x0, 0, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", x0, f(x0), n, 0]
        if np.isclose(f_x1, 0, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", x1, f(x1), n, 1]

        if f_x0 * f_x1 > 0:
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", None, None, n, 4]

        x_new = (x0 * f_x1 - x1 * f_x0) / (f_x1 - f_x0)

        if np.isclose(x_new, x0, atol=eps) or np.isclose(x_new, x1, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", f"{x_new:<10.5}", f"{f(x_new):<10.5}", n, 2]

        if f(x0) * f(x_new) < 0:
            x1 = x_new
        else:
            x0 = x_new

    return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", None, None, Nmax, 3]

def find_roots(a, b, h, eps, Nmax, f):    
    roots = []
    x = a
    n = 1
    k = 0
    while ((x < b) and (k < 2)):
        
        x1 = min(x + h, b)
        if f(x) * f(x1) < 0:
            root = chord_method(x, x1, eps, Nmax, n, f)
            roots.append(root)
            k += 1
            n += 1
        x = x1
    return roots

def plot_function_1(a, b, root_1, root_2):

    x = np.linspace(a, b, 300)
    y1 = [f(x) for x in x]
    y2 = [g(x) for x in x]

    marks = np.linspace(float(root_1), float(root_2))
    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, lw=2)
    plt.plot(x, y2, lw=2)

    y1 = [f(x) for x in marks]
    y2 = [g(x) for x in marks]
    plt.fill_between(marks, y1, y2, color='green', alpha=0.4)
    plt.fill_between(marks, y1, y2, color='green', alpha=0.4)

    plt.plot(float(root_1), f(float(root_1)), 'ro')

    plt.plot(float(root_2), f(float(root_2)), 'ro')

    plt.axhline(0, color='black', lw=0.5, ls='--')
    plt.axvline(0, color='black', lw=0.5, ls='--')
    plt.title('График функции и ее корни')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid()
    plt.show()

def plot_function_2(a, b, roots):

    x = np.linspace(a, b, 300)
    y1 = [f(x) for x in x]
    y2 = [g(x) for x in x]


    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, lw=2)
    plt.plot(x, y2, lw=2)

    plt.fill_between(x, y1, y2, color='green', alpha=0.4)
    plt.fill_between(x, y1, y2, color='green', alpha=0.4)

    plt.axhline(0, color='black', lw=0.5, ls='--')
    plt.axvline(0, color='black', lw=0.5, ls='--')
    plt.title('График функции и ее корни')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid()
    plt.show()


def calculations():
    x_start = float(for_start.get())
    x_end = float(for_end.get())
    epsilon = 1e-10
    step = 0.25
    iterations = 1000

    new_roots = find_roots(x_start, x_end, step, epsilon, iterations, f_minus_g) 
    roots = [] 
    for root_info in new_roots: 
        roots.append(root_info[2])
    if len(roots) < 2:
        plot_function_2(x_start, x_end, roots[0], roots[1])
    else:
        plot_function_1(x_start, x_end, roots[0], roots[1])

def plot_function_2(a, b, roots):

    x = np.linspace(a, b, 300)
    y1 = [f(x) for x in x]
    y2 = [g(x) for x in x]


    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, lw=2)
    plt.plot(x, y2, lw=2)

    plt.fill_between(x, y1, y2, color='green', alpha=0.4)
    plt.fill_between(x, y1, y2, color='green', alpha=0.4)


    plt.axhline(0, color='black', lw=0.5, ls='--')
    plt.axvline(0, color='black', lw=0.5, ls='--')
    plt.title('График функции и ее корни')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid()
    plt.show()

def calculations():
    x_start = float(for_start.get())
    x_end = float(for_end.get())
    epsilon = 1e-10
    step = 0.25
    iterations = 1000

    new_roots = find_roots(x_start, x_end, step, epsilon, iterations, f_minus_g) 
    roots = [] 
    for root_info in new_roots: 
        roots.append(root_info[2])
    if len(roots) < 2:
        plot_function_2(x_start, x_end, roots)
    else:
        plot_function_1(x_start, x_end, roots[0], roots[1])



first_for_function = Entry(window, font=('Courier new', 20), width=30)
first_for_function.place(width=600*0.5, height=600*0.075, x=600*0.05, y=600*0.1)
(Label(window, text='f(x)', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=400*0.075, x=600*0.05, y=20)

second_for_function = Entry(window, font=('Courier new', 20), width=30)
second_for_function.place(width=600*0.5, height=600*0.075, x=600*0.05, y=1400*0.1)
(Label(window, text='g(x)', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=145*0.75)

for_start = Entry(window, font=('Courier new', 20), width=30)
for_start.place(width=600*0.5, height=600*0.075, x=600*0.05, y=2200*0.1)
(Label(window, text='Начало отрезка', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=250*0.75)

for_end = Entry(window, font=('Courier new', 20), width=30)
for_end.place(width=600*0.5, height=600*0.075, x=600*0.05, y=3000*0.1)
(Label(window, text='Конец отрезка', font=('Courier new', 20), anchor='w')).place(width=600*0.5, height=300*0.075, x=600*0.05, y=360*0.75)

for_calculations = Button(window, text='=', font=('Courier new', 100), bg='salmon2', command=calculations)
for_calculations.place(width=200, height=275, x=350, y=60)

window.mainloop() 