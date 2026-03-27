#Лабораторная работа по Python № 3 ИУ7-22Б Соколов Сергей 
from tkinter import Tk, Button, Label, messagebox, Menu, Text, ttk, Radiobutton, BOTH, END, filedialog, scrolledtext, INSERT, WORD
from PIL import *
from lab_03_modules import *

#Создание окна

window = Tk() 
window['bg'] = 'seashell2'
window.title('Стенография')
window.geometry('300x300')
window.resizable(width=False, height=False)


def for_extraction():
    text_area.delete("1.0", "end-1c")
    text, flag = extraction_logic()
    if flag == True:
        text_area.insert(INSERT, text)
    else:
        text_area.insert(INSERT, text[:-1])



# Отрисовка кнопок
coding_text = Text(window, font=('Courier new', 15), bg='gray65', width=30)
coding_text.place(y=0.20*400, height=0.2*400, relwidth=1)

text_area = scrolledtext.ScrolledText(window, wrap=WORD, font=('Courier new', 15), bg='gray65', width=30)
text_area.place(y=220, height=0.2*400, relwidth=1)


choice_of_operation_1 = Button(window,  anchor='w', font=('Courier new', 15), bg="AntiqueWhite3", text='Зашифровать сообщение', command=lambda: concealment_logic(str(coding_text.get("1.0", "end-1c"))))
choice_of_operation_1.place(relx=0, y=0.05*400, height=0.15*400, relwidth=1)

choice_of_operation_2 = Button(window, anchor='w', font=('Courier new', 15), bg="AntiqueWhite3", text='Расшифровать изображение', command=for_extraction)
choice_of_operation_2.place(relx=0, y=0.4*400, height=0.15*400, relwidth=1)

"""#Имя разработчика
name = Label(window, text='Соколов С.К.', font=('Courier new', 15), bg='seashell2')
name.place(x=0.38*400, y=220)
group = Label(window, text='ИУ7-22Б.', font=('Courier new', 15), bg='seashell2')
group.place(x=0.5*400, y=250)"""

window.mainloop() 