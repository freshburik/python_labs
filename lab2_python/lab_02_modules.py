import numpy as np
def chord_method(x0, x1, eps, Nmax, m, f):
    # Метод хорд. Находит корень функции на отрезке [x0, x1].
    x_start = x0
    x_end = x1
    for n in range(Nmax):
        
        f_x0 = f(x0)
        f_x1 = f(x1)

        if np.isclose(f_x0, 0, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", x0, f(x0), n, 0]  # Код 0: корень найден в x0
        if np.isclose(f_x1, 0, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", x1, f(x1), n, 1]  # Код 1: корень найден в x1

        # Проверка на одинаковый знак
        if f_x0 * f_x1 > 0:
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", None, None, n, 4]  # Код 4: метод не может быть применен

        # Находим новый x по методу хорд
        x_new = (x0 * f_x1 - x1 * f_x0) / (f_x1 - f_x0)

        if np.isclose(x_new, x0, atol=eps) or np.isclose(x_new, x1, atol=eps):
            return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", f"{x_new:<10.5}", f"{f(x_new):<10.5}", n, 2]  # Код 2: корень найден в x_new

        # Обновляем отрезок
        if f(x0) * f(x_new) < 0:
            x1 = x_new
        else:
            x0 = x_new

    return [m, f"{x_start:<10.5}" + f"{x_end:<10.5}", None, None, Nmax, 3]  # Код 3: метод не сошелся

def find_roots(a, b, h, eps, Nmax, f):
    # Находит корни функции на заданном отрезке [a, b].
    
    roots = []
    x = a
    n = 1
    while x < b:
        
        x1 = min(x + h, b)
        if f(x) * f(x1) < 0:
            root = chord_method(x, x1, eps, Nmax, n, f)
            roots.append(root)
            n += 1
        x = x1
    return roots
