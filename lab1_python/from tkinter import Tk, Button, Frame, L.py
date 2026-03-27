from tkinter import Tk, Button, Frame, Label
numbers = [[], []]
main_number = [0]
action = ['']

window = Tk() 


window.title('Калькулятор')
window.geometry('500x600')
window.resizable(width=False, height=False)
numbers = [[], []]
frame = Frame(window)
frame.place(relwidth=0.7, relheight=0.7)
(Label(window, text='-->', font=30)).place(relx=0.1, rely=0.1)
(Label(window, text=('-' * 35), font=30)).place(relx=0.2, rely=0.3)
number_one = Label(window, text='хуй', font=30)
number_one.place(relx=0.2, rely=0.1)
print(window.winfo_children())
def on_the_click(event):
    
    if event.char == '1':
        number_one = Label(window, text='хуй', font=30)
        number_one.place(relx=0.2, rely=0.1)
        
        print('хуй')
    elif event.char == '2':
        number_one = Label(window, text='хуйййййй', font=30)
        number_one.place(relx=0.2, rely=0.1)
        print('хуйййййййй')
    elif event.char == '0':
        number_one = Label(window, text='', font=30)
        number_one.place(relx=0.2, rely=0.1)
        print('')
    print(window.winfo_children())
window.bind('<Key>', on_the_click)

window.mainloop() 

