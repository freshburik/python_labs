from PIL import Image
from tkinter import Tk, Button, Label, messagebox, Menu, Text, ttk, Radiobutton, BOTH, END, filedialog

TERMINATOR = '/'
# Функция для логики сокрытия строки в изображении
def concealment_logic(string: "str"):
    string += TERMINATOR

    bits = []
    for byte in string.encode('ascii'):
        bits.extend([int(b) for b in bin(byte)[2:].zfill(8)])

    image_path = filedialog.askopenfilename(title="Выберите изображение", 
        filetypes=[("Изображения", "*.bmp"), ("Все файлы", "*.*")])
    
    if not image_path:
        return
    
    img = Image.open(image_path)
    pixels = img.load()
    width, height = img.size
    
    if len(bits) > width * height * 3:
        messagebox.showerror("Ошибка", "Недостаточно места в изображении!")
        return
    
    bit_index = 0
    for y in range(height):
        for x in range(width):

            if bit_index >= len(bits):
                break
            
            r, g, b, *other = pixels[x, y]
            
            if bit_index < len(bits):

                r = (r & 0xFE) | bits[bit_index]
                bit_index += 1
            if bit_index < len(bits):
                g = (g & 0xFE) | bits[bit_index]
                bit_index += 1
            if bit_index < len(bits):
                b = (b & 0xFE) | bits[bit_index]
                bit_index += 1
            
            pixels[x, y] = (r, g, b, *other)
    
    output_path = filedialog.asksaveasfilename(
        title="Сохранить изображение",
        defaultextension=".bmp",
        filetypes=[("BMP", "*.bmp"), ("Все файлы", "*.*")]
    )

    if output_path:
        img.save(output_path)

# Функция для раскодировки изображения.
def extraction_logic():
    image_path = filedialog.askopenfilename(
        title="Выберите изображение",
        filetypes=[("Изображения", "*.bmp"), ("Все файлы", "*.*")]
    )

    if not image_path:
        return
    
    img = Image.open(image_path)
    pixels = img.load()
    width, height = img.size
    
    current_byte = []
    extracted_text = ""
    
    for y in range(height):
        for x in range(width):

            r, g, b, *_ = pixels[x, y]
            
            for channel in (r, g, b):

                current_byte.append(channel & 1)
                
                if len(current_byte) == 8:
                    byte = int(''.join(map(str, current_byte)), 2)
                    char = chr(byte)
                    
                    if char == TERMINATOR:
                        return extracted_text, True
                    
                    extracted_text += char
                    current_byte = []
    print(extracted_text)
    return extracted_text, False