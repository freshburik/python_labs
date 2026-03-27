#Лабораторная работа по Python № 3 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Label, messagebox, Menu, Text, ttk, Radiobutton, BOTH, END, filedialog, scrolledtext, INSERT, WORD
from PIL import *
from lab_03_def_alf import *

#Создание окна

window = Tk() 
window['bg'] = 'seashell2'
window.title('Закраска')
window.geometry('300x100')
window.resizable(width=False, height=False)



choice_of_operation_1 = Button(window,  anchor='w', font=('Courier new', 15), bg="AntiqueWhite3", text='Закрасить', command=concealment_logic)
choice_of_operation_1.place(y=0.05*400, height=0.15*400, relwidth=1)


window.mainloop() 