from typing import List, Tuple

def point_in_triangle(pt, triangle):
    """
    Проверяет, лежит ли точка внутри треугольника.
    Используется метод barycentric coordinates.
    """
    A, B, C = triangle
    x, y = pt

    def area(x1, y1, x2, y2, x3, y3):
        return abs((x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2.0)

    A_total = area(A[0], A[1], B[0], B[1], C[0], C[1])
    A1 = area(x, y, B[0], B[1], C[0], C[1])
    A2 = area(A[0], A[1], x, y, C[0], C[1])
    A3 = area(A[0], A[1], B[0], B[1], x, y)

    return abs(A_total - (A1 + A2 + A3)) < 1e-5

def find_triangle_with_equal_points(set1, set2):
    """
    Ищет треугольник из set1, внутри которого одинаковое количество точек из set1 и set2.
    Возвращает (треугольник, кол-во точек set1 внутри, кол-во точек set2 внутри).
    Если решения нет, возвращает (None, 0, 0).
    """
    n = len(set1)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                triangle = [set1[i], set1[j], set1[k]]
                count1 = 0
                count2 = 0

                for pt in set1:
                    if pt not in triangle and point_in_triangle(pt, triangle):
                        count1 += 1

                for pt in set2:
                    if point_in_triangle(pt, triangle):
                        count2 += 1

                if count1 == count2 and count1 > 0:
                    return (triangle, count1, count2)

    return (None, 0, 0)