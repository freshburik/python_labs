# Лабораторная работа по python №4 Соколов Сергей ИУ7-22Б
import tkinter as tk
from tkinter import ttk, messagebox
from geometry_lib import find_triangle_with_equal_points

set1_points = []  # Множество A (вершины треугольников)
set2_points = []  # Множество B (точки внутри)
result_triangle = None
result_counts = (0, 0)

root = tk.Tk()
root.title('Лабораторная работа "Поиск треугольника"')

def create_widgets():
    global set_var, set1_table, set2_table, canvas, result_text
    
    control_frame = ttk.Frame(root)
    control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

    ttk.Button(control_frame, text="Найти треугольник", command=find_triangle).pack(side=tk.LEFT)
    ttk.Button(control_frame, text="Очистить результаты", command=clear_results).pack(side=tk.LEFT)
    ttk.Button(control_frame, text="Очистить всё", command=clear_all).pack(side=tk.LEFT)

    main_frame = ttk.Frame(root)
    main_frame.pack(fill=tk.BOTH, expand=True)

    

    create_points_tables(main_frame)

    

    canvas = tk.Canvas(main_frame, bg="white", width=400, height=400)
    canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
    canvas.bind("<Button-1>", lambda event: canvas_click(event, 1))
    canvas.bind("<Button-3>", lambda event: canvas_click(event, 2))

    
    result_text = tk.Text(root, height=5, state=tk.DISABLED)
    result_text.pack(fill=tk.X, padx=5, pady=5)

def create_points_tables(parent):
    global set1_table, set2_table, set1_x_entry, set1_y_entry, set2_x_entry, set2_y_entry
    
    table_frame = ttk.Frame(parent)
    table_frame.pack(side=tk.LEFT, fill=tk.Y)


    ttk.Label(table_frame, text="Множество A (вершины треугольника)").pack()
    set1_table = ttk.Treeview(table_frame, columns=("x", "y"), show="headings", height=10)
    set1_table.heading("x", text="X")
    set1_table.heading("y", text="Y")
    set1_table.pack()


    ttk.Button(table_frame, text="Добавить", command=lambda: add_point_from_entry(1)).pack()
    ttk.Button(table_frame, text="Удалить выбранное", command=lambda: delete_selected_point(1)).pack()


    entry_frame = ttk.Frame(table_frame)
    entry_frame.pack()
    ttk.Label(entry_frame, text="X:").grid(row=0, column=0)
    set1_x_entry = ttk.Entry(entry_frame, width=5)
    set1_x_entry.grid(row=0, column=1)
    ttk.Label(entry_frame, text="Y:").grid(row=0, column=2)
    set1_y_entry = ttk.Entry(entry_frame, width=5)
    set1_y_entry.grid(row=0, column=3)


    ttk.Label(table_frame, text="Множество B (точки внутри)").pack()
    set2_table = ttk.Treeview(table_frame, columns=("x", "y"), show="headings", height=10)
    set2_table.heading("x", text="X")
    set2_table.heading("y", text="Y")
    set2_table.pack()

    
    ttk.Button(table_frame, text="Добавить", command=lambda: add_point_from_entry(2)).pack()
    ttk.Button(table_frame, text="Удалить выбранное", command=lambda: delete_selected_point(2)).pack()

    
    entry_frame = ttk.Frame(table_frame)
    entry_frame.pack()
    ttk.Label(entry_frame, text="X:").grid(row=0, column=0)
    set2_x_entry = ttk.Entry(entry_frame, width=5)
    set2_x_entry.grid(row=0, column=1)
    ttk.Label(entry_frame, text="Y:").grid(row=0, column=2)
    set2_y_entry = ttk.Entry(entry_frame, width=5)
    set2_y_entry.grid(row=0, column=3)

# Добавлние точки из полей ввода в указанное множество.
def add_point_from_entry(set_num):
    try:
        if set_num == 1:

            x = float(set1_x_entry.get())
            y = float(set1_y_entry.get())
            set1_points.append((x, y))
            set1_table.insert("", tk.END, values=(x, y))
        else:
            x = float(set2_x_entry.get())
            y = float(set2_y_entry.get())
            
            set2_points.append((x, y))
            set2_table.insert("", tk.END, values=(x, y))


        redraw_canvas()
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа для координат X и Y")

# Удаляение выбранной точки из указаннго множества.
def delete_selected_point(set_num):
    if set_num == 1:
        selected = set1_table.selection()
        if selected:
            index = set1_table.index(selected[0])
            set1_points.pop(index)
            set1_table.delete(selected[0])
            redraw_canvas()
    else:
        selected = set2_table.selection()
        if selected:
            index = set2_table.index(selected[0])
            set2_points.pop(index)
            set2_table.delete(selected[0])
            redraw_canvas()

# Обработка клика на холсте - добавляет точку в указанное множество
def canvas_click(event, set_num):
    x, y = event.x, event.y
    if set_num == 1:  # Левая кнопка - множество A
        set1_points.append((x, y))
        set1_table.insert("", tk.END, values=(x, y))
    else:  # Правая кнопка - множество B
        set2_points.append((x, y))
        set2_table.insert("", tk.END, values=(x, y))
    redraw_canvas()

def redraw_canvas():
    canvas.delete("all")

    for x, y in set1_points:
        canvas.create_oval(x-3, y-3, x+3, y+3, fill="blue", outline="blue")

    for x, y in set2_points:
        canvas.create_oval(x-3, y-3, x+3, y+3, fill="red", outline="red")

    # Рисуем результат (треугольник зеленый)
    if result_triangle:
        A, B, C = result_triangle
        canvas.create_polygon(A[0], A[1], B[0], B[1], C[0], C[1], fill="", outline="green", width=2)

def find_triangle():
    global result_triangle, result_counts
    
    if len(set1_points) < 3:
        messagebox.showerror("Ошибка", "В множестве A должно быть хотя бы 3 точки")
        return

    clear_results()
    result_triangle, count1, count2 = find_triangle_with_equal_points(set1_points, set2_points)
    result_counts = (count1, count2)

    if result_triangle:
        result_text.config(state=tk.NORMAL)
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"Найден треугольник с вершинами:\n")
        for pt in result_triangle:
            result_text.insert(tk.END, f"({pt[0]:.1f}, {pt[1]:.1f}) ")
        result_text.insert(tk.END, f"\nВнутри: {count1} точек из множества A и {count2} точек из множества B")
        result_text.config(state=tk.DISABLED)
        redraw_canvas()
    else:
        messagebox.showinfo("Результат", "Подходящий треугольник не найден")

# Зачистка области 
def clear_results():
    global result_triangle, result_counts
    result_triangle = None
    result_counts = (0, 0)
    result_text.config(state=tk.NORMAL)
    result_text.delete(1.0, tk.END)
    result_text.config(state=tk.DISABLED)
    redraw_canvas()

# Очистка данных
def clear_all():
    global set1_points, set2_points
    set1_points = []
    set2_points = []
    set1_table.delete(*set1_table.get_children())
    set2_table.delete(*set2_table.get_children())
    clear_results()
    redraw_canvas()

create_widgets()
root.mainloop()