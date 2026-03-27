# Лабораторная работа по python №4 (Защита) Соколов Сергей ИУ7-22Б
import tkinter as tk
from tkinter import ttk, messagebox
from geometry_lib_defence import find_circle_with_most_inside

circles = []
result_circle = None
result_count = 0

root = tk.Tk()
root.title('Лабораторная работа "Поиск треугольника"')

def create_widgets():
    global canvas, result_text, radius_entry
    
    control_frame = ttk.Frame(root)
    control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

    ttk.Button(control_frame, text="Найти", command=find_circle).pack(side=tk.LEFT)
    ttk.Button(control_frame, text="Очистить результаты", command=clear_results).pack(side=tk.LEFT)
    ttk.Button(control_frame, text="Очистить всё", command=clear_all).pack(side=tk.LEFT)

    
    radius_frame = ttk.Frame(control_frame)
    radius_frame.pack(side=tk.RIGHT)



    ttk.Label(radius_frame, text="Радиус:").pack(side=tk.LEFT)
    
    radius_entry = ttk.Entry(radius_frame, width=5)
    radius_entry.pack(side=tk.LEFT)
    radius_entry.insert(0, "30") 

    
    main_frame = ttk.Frame(root)
    
    main_frame.pack(fill=tk.BOTH, expand=True)


    canvas = tk.Canvas(main_frame, bg="white", width=500, height=500)
    
    canvas.pack(fill=tk.BOTH, expand=True)
    canvas.bind("<Button-1>", canvas_click)

    
    result_text = tk.Text(root, height=5, state=tk.DISABLED)
    
    result_text.pack(fill=tk.X, padx=5, pady=5)

def canvas_click(event):
    try:
        radius = float(radius_entry.get())
        
        if radius <= 0:
            messagebox.showerror("Ошибка", "Радиус должен быть положительным числом")
            return
            
        circles.append((event.x, event.y, radius))
        
        redraw_canvas()
    except ValueError:
        messagebox.showerror("Ошибка", "Введите число для радиуса")

def redraw_canvas():
    canvas.delete("all")
    
    for x, y, r in circles:
        canvas.create_oval(x-r, y-r, x+r, y+r, outline="blue", width=2)
    

    if result_circle:
        x, y, r = result_circle
        canvas.create_oval(x-r, y-r, x+r, y+r, outline="red", width=3)

def find_circle():
    global result_circle, result_count
    
    if len(circles) < 2:
        messagebox.showerror("Результат", "Не найдено окружностей")
        return
    
    clear_results()
    result_circle, result_count = find_circle_with_most_inside(circles)
    
    if result_circle:
        x, y, r = result_circle
        result_text.config(state=tk.NORMAL)
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"Найдена окружность:\n")
        
        result_text.insert(tk.END, f"Центр: ({x:.1f}, {y:.1f}), Радиус: {r:.1f}\n")
        result_text.insert(tk.END, f"Количество окружностей внутри: {result_count}")
        result_text.config(state=tk.DISABLED)
        redraw_canvas()
    else:
        messagebox.showinfo("Результат", "Не найдено окружностей")

def clear_results():
    global result_circle, result_count
    
    result_circle = None
    result_count = 0
    result_text.config(state=tk.NORMAL)
    
    result_text.delete(1.0, tk.END)
    result_text.config(state=tk.DISABLED)
    redraw_canvas()

def clear_all():
    global circles
    circles = []
    
    
    clear_results()

create_widgets()
root.mainloop()