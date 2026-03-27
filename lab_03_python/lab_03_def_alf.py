from PIL import Image
from tkinter import Tk, Button, Label, messagebox, Menu, Text, ttk, Radiobutton, BOTH, END, filedialog

def is_prime(n: int, num) -> bool:
    flag = 1
    x = num
    for i in range(num, n // 2):
        if (n % i == 0):
            flag = 0
            x = n
    return flag, x

# Функция для закраски
def concealment_logic():
    image_path = filedialog.askopenfilename(title="Выберите изображение", 
        filetypes=[("Изображения", "*.bmp"), ("Все файлы", "*.*")])
    
    if not image_path:
        return
    
    img = Image.open(image_path)
    width, height = img.size
    
    pixels = img.load()
        # Начальная позиция (центр)
    x, y = width // 2, height // 2  # Начинаем из центра
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # право, низ, лево, верх
    current_dir = 0
    step_size = 1
    step_count = 0
    steps_in_dir = 1
    direction_changes = 0
    last_number = 1
    step_number = 0  # Счетчик всех шагов
    
    while 0 <= x < width and 0 <= y < height:
        step_number += 1
        
        # Закрашиваем только на простых шагах
        flag, last_number = is_prime(step_number, last_number)
        if flag == 1:
            pixels[x, y] = (255, 255, 255)  # Белый цвет
        
        # Двигаемся
        dx, dy = directions[current_dir]
        x += dx
        y += dy
        step_count += 1
        
        # Меняем направление при необходимости
        if step_count == steps_in_dir:
            step_count = 0
            current_dir = (current_dir + 1) % 4
            direction_changes += 1
            if direction_changes % 2 == 0:
                steps_in_dir += 1
    
    output_path = filedialog.asksaveasfilename(
        title="Сохранить изображение",
        defaultextension=".bmp",
        filetypes=[("BMP", "*.bmp"), ("Все файлы", "*.*")]
    )

    if output_path:
        img.save(output_path)